"""
RAG (Retrieval-Augmented Generation) Engine for Legal Documents
Handles text chunking, semantic retrieval, and AI question answering
with graceful fallback to extractive QA when OpenAI quota/API is unavailable.
"""

import os
import re
from typing import Dict, List, Optional
from openai import OpenAI

class RAGEngine:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.client = None
        if self.api_key:
            try:
                self.client = OpenAI(api_key=self.api_key)
            except Exception as e:
                print(f"OpenAI client init notice: {e}")
                self.client = None
        self.preferred_models = ["gpt-4o-mini", "gpt-4", "gpt-3.5-turbo"]

    def chunk_text(self, text: str, chunk_size: int = 600, overlap: int = 100) -> List[Dict]:
        """Split text into overlapping semantic chunks with section detection"""
        # Split by double newlines or numbered sections first
        paragraphs = re.split(r'\n{2,}|\n(?=\d+\.\s+[A-Z])', text)
        chunks = []
        current_chunk = ""
        current_section = "General"

        for p in paragraphs:
            p = p.strip()
            if not p:
                continue

            # Detect section header
            section_match = re.match(r'^(\d+\.?\s+[A-Z\s]{3,30})', p)
            if section_match:
                current_section = section_match.group(1).strip()

            if len(current_chunk) + len(p) < chunk_size:
                current_chunk += "\n\n" + p if current_chunk else p
            else:
                if current_chunk:
                    chunks.append({
                        'text': current_chunk.strip(),
                        'section': current_section
                    })
                current_chunk = p

        if current_chunk:
            chunks.append({
                'text': current_chunk.strip(),
                'section': current_section
            })

        # Fallback if chunks list is empty
        if not chunks and text.strip():
            chunks.append({'text': text.strip(), 'section': 'Document'})

        return chunks

    def retrieve_relevant_chunks(self, query: str, chunks: List[Dict], top_k: int = 4) -> List[Dict]:
        """Score and retrieve the most relevant chunks for a given query"""
        query_words = set(re.findall(r'\b[a-zA-Z]{3,}\b', query.lower()))
        # Remove common stop words
        stop_words = {'what', 'when', 'where', 'which', 'who', 'whom', 'this', 'that', 'with', 'from', 'have', 'does', 'about'}
        query_terms = query_words - stop_words

        if not query_terms:
            return chunks[:top_k]

        scored_chunks = []
        for chunk in chunks:
            text_lower = chunk['text'].lower()
            section_lower = chunk.get('section', '').lower()

            score = 0
            # Term frequency & section bonus
            for term in query_terms:
                count = text_lower.count(term)
                score += count * 2
                if term in section_lower:
                    score += 5

            # Semantic topic boosts
            if any(w in query.lower() for w in ['obligation', 'duty', 'duties', 'responsible', 'shall', 'must']):
                if any(w in text_lower for w in ['shall', 'must', 'agree to', 'obligat', 'deliver', 'payment', 'confidential']):
                    score += 4
            if any(w in query.lower() for w in ['cost', 'fee', 'charge', 'price', 'pay', 'penalty']):
                if any(w in text_lower for w in ['$', 'fee', 'charge', 'cost', 'penalt', 'payment']):
                    score += 4
            if any(w in query.lower() for w in ['cancel', 'terminate', 'refund', 'end']):
                if any(w in text_lower for w in ['cancel', 'terminat', 'refund', 'notice period']):
                    score += 4
            if any(w in query.lower() for w in ['privacy', 'data', 'track', 'cookie']):
                if any(w in text_lower for w in ['privacy', 'data', 'collect', 'third-party', 'cookie']):
                    score += 4

            scored_chunks.append((score, chunk))

        scored_chunks.sort(key=lambda x: x[0], reverse=True)
        return [c for score, c in scored_chunks[:top_k]]

    def answer_question(self, query: str, document_text: str, chunks: Optional[List[Dict]] = None) -> str:
        """
        Answers a user query using RAG.
        Tries OpenAI first; if quota/API fails, uses local heuristic QA.
        """
        if not chunks:
            chunks = self.chunk_text(document_text)

        relevant_chunks = self.retrieve_relevant_chunks(query, chunks)
        context = "\n\n---\n\n".join([c['text'] for c in relevant_chunks])

        # Attempt OpenAI completion if client exists
        if self.client:
            for model_name in self.preferred_models:
                try:
                    system_prompt = (
                        "You are an AI Legal Documents Assistant specialized in analyzing legal agreements. "
                        "Answer the user's question clearly, accurately, and thoroughly using the provided document excerpt. "
                        "Format your answer with clean headings, numbered lists, or bullet points where appropriate. "
                        "Explain any legal jargon in simple, 5th-grade English. "
                        "If the document doesn't contain information to answer the question, state so clearly."
                    )
                    user_prompt = f"DOCUMENT EXCERPTS:\n{context}\n\nUSER QUESTION: {query}"

                    response = self.client.chat.completions.create(
                        model=model_name,
                        messages=[
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt}
                        ],
                        temperature=0.2,
                        max_tokens=600
                    )
                    return response.choices[0].message.content.strip()
                except Exception as e:
                    err_str = str(e)
                    print(f"OpenAI error with {model_name}: {err_str[:120]}")
                    if "429" in err_str or "quota" in err_str or "credits" in err_str:
                        # Quota exceeded, fall back directly to local engine
                        break
                    continue

        # Fallback to intelligent local extractive QA
        return self._local_extractive_answer(query, document_text, relevant_chunks)

    def _local_extractive_answer(self, query: str, full_text: str, relevant_chunks: List[Dict]) -> str:
        """Intelligent local legal QA when OpenAI API is not available or has 0 credits"""
        q = query.lower()

        # Check for Key Obligations
        if any(w in q for w in ['obligation', 'obligations', 'parties', 'duties', 'responsibilities']):
            obligations = []
            lines = full_text.split('\n')
            for line in lines:
                l_str = line.strip()
                if not l_str or len(l_str) < 15:
                    continue
                if re.search(r'\b(shall|must|agrees? to|will deliver|required to|maintain)\b', l_str, re.IGNORECASE):
                    # Clean numbering
                    cleaned = re.sub(r'^\d+(\.\d+)*\s*', '', l_str)
                    if cleaned not in obligations and len(cleaned) > 20:
                        obligations.append(cleaned)
                    if len(obligations) >= 4:
                        break

            if obligations:
                ans = "### Key Obligations:\n"
                for idx, ob in enumerate(obligations, 1):
                    ans += f"{idx}. **{ob}**\n"
                ans += "\n*Note: These obligations are extracted directly from the terms of your agreement.*"
                return ans

        # Check for Hidden Costs / Fees
        if any(w in q for w in ['cost', 'costs', 'fee', 'fees', 'charge', 'charges', 'price', 'hidden']):
            fee_lines = []
            for line in full_text.split('\n'):
                line_str = line.strip()
                if re.search(r'(\$\d+|\bfee\b|\bcharge\b|\bpenalty\b|\bsurcharge\b)', line_str, re.IGNORECASE):
                    cleaned = re.sub(r'^\d+(\.\d+)*\s*', '', line_str)
                    if cleaned and cleaned not in fee_lines:
                        fee_lines.append(cleaned)
                    if len(fee_lines) >= 5:
                        break

            if fee_lines:
                ans = "### Financial Terms & Hidden Costs:\n"
                for idx, fee in enumerate(fee_lines, 1):
                    ans += f"{idx}. **{fee}**\n"
                ans += "\n*Tip: Pay close attention to recurring annual charges and extra penalty fees.*"
                return ans

        # Check for Cancellation / Termination / Refund
        if any(w in q for w in ['cancel', 'cancellation', 'terminate', 'termination', 'refund']):
            cancel_lines = []
            for line in full_text.split('\n'):
                line_str = line.strip()
                if re.search(r'\b(cancel|terminat|refund|notice period)\b', line_str, re.IGNORECASE):
                    cleaned = re.sub(r'^\d+(\.\d+)*\s*', '', line_str)
                    if cleaned and cleaned not in cancel_lines:
                        cancel_lines.append(cleaned)
                    if len(cancel_lines) >= 4:
                        break

            if cancel_lines:
                ans = "### Cancellation & Refund Policy:\n"
                for idx, item in enumerate(cancel_lines, 1):
                    ans += f"{idx}. **{item}**\n"
                return ans

        # Check for Privacy / Data usage
        if any(w in q for w in ['privacy', 'data', 'sharing', 'track', 'cookie']):
            privacy_lines = []
            for line in full_text.split('\n'):
                line_str = line.strip()
                if re.search(r'\b(privacy|data|collect|third-party|cookie|track)\b', line_str, re.IGNORECASE):
                    cleaned = re.sub(r'^\d+(\.\d+)*\s*', '', line_str)
                    if cleaned and cleaned not in privacy_lines:
                        privacy_lines.append(cleaned)
                    if len(privacy_lines) >= 4:
                        break

            if privacy_lines:
                ans = "### Privacy & Data Usage Terms:\n"
                for idx, item in enumerate(privacy_lines, 1):
                    ans += f"{idx}. **{item}**\n"
                return ans

        # Check for Force Majeure / Act of God / Liability
        if any(w in q for w in ['act of god', 'force majeure', 'liability', 'disaster', 'warranty']):
            liability_lines = []
            for line in full_text.split('\n'):
                line_str = line.strip()
                if re.search(r'\b(force majeure|act of god|liability|warranty|disaster|pandemic)\b', line_str, re.IGNORECASE):
                    cleaned = re.sub(r'^\d+(\.\d+)*\s*', '', line_str)
                    if cleaned and cleaned not in liability_lines:
                        liability_lines.append(cleaned)
                    if len(liability_lines) >= 4:
                        break

            if liability_lines:
                ans = "### Liability & Force Majeure Clauses:\n"
                for idx, item in enumerate(liability_lines, 1):
                    ans += f"{idx}. **{item}**\n"
                return ans

        # General query: synthesize from relevant chunks
        if relevant_chunks:
            combined = "\n\n".join([c['text'] for c in relevant_chunks[:2]])
            sentences = [s.strip() for s in re.split(r'\. |\n', combined) if len(s.strip()) > 20][:4]
            ans = f"Based on the relevant clauses in your document:\n\n"
            for idx, s in enumerate(sentences, 1):
                ans += f"{idx}. {s}.\n"
            return ans

        return "Could not find specific clauses regarding that query in the uploaded document. Please check the wording or try asking another question."

