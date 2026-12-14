"""
Legal Text Analyzer
Uses OpenAI GPT to identify and explain legal risks
"""

import os
import json
from typing import Dict, List
from openai import OpenAI


class LegalAnalyzer:
    def __init__(self, api_key: str = None):
        """Initialize with OpenAI API key"""
        if api_key is None:
            api_key = os.getenv('OPENAI_API_KEY')
        
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4"  # Using GPT-4 for better legal analysis
    
    def analyze_text(self, text: str) -> Dict:
        """
        Analyze legal text for:
        - Hidden Costs
        - Privacy Risks
        - Cancellation Penalties
        - Act of God clauses
        
        Returns dict with identified clauses and explanations
        """
        
        prompt = f"""You are a legal document auditor. Analyze this legal text and identify:
1. HIDDEN COSTS: Any extra charges, fees, penalties, surcharges
2. PRIVACY RISKS: Data usage, sharing with third parties, data retention
3. CANCELLATION PENALTIES: Cancellation fees, termination clauses, refund restrictions
4. ACT OF GOD: Force majeure clauses, liability exclusions for unforeseen events

For each item found, provide:
- The exact text from the document
- A 5th-grade level explanation (use simple words, short sentences)
- Risk level (High, Medium, Low)

Return response as a JSON object with these keys:
{{
    "hidden_costs": [
        {{"text": "...", "explanation": "...", "risk_level": "..."}}
    ],
    "privacy_risks": [
        {{"text": "...", "explanation": "...", "risk_level": "..."}}
    ],
    "cancellation_penalties": [
        {{"text": "...", "explanation": "...", "risk_level": "..."}}
    ],
    "act_of_god": [
        {{"text": "...", "explanation": "...", "risk_level": "..."}}
    ],
    "summary": "Brief overview of main risks"
}}

LEGAL TEXT TO ANALYZE:
{text}

Remember: Use VERY simple language, as if explaining to a 5th grader.
"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a legal document auditor who explains complex legal terms in simple, 5th-grade English. Always respond with valid JSON."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                max_tokens=2000
            )
            
            # Parse the response
            response_text = response.choices[0].message.content
            
            # Try to extract JSON from response
            try:
                result = json.loads(response_text)
            except json.JSONDecodeError:
                # If direct JSON parsing fails, try to extract JSON from text
                import re
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    result = json.loads(json_match.group())
                else:
                    result = self._create_fallback_response(response_text)
            
            return result
        
        except Exception as e:
            print(f"Error analyzing legal text via OpenAI: {str(e)}")
            return self._create_heuristic_analysis(text)
    
    def _create_heuristic_analysis(self, text: str) -> Dict:
        """Heuristic risk analysis when OpenAI API is unavailable or has exceeded quota"""
        import re
        lines = [line.strip() for line in text.split('\n') if len(line.strip()) > 15]

        hidden_costs = []
        privacy_risks = []
        cancellation = []
        act_of_god = []

        for line in lines:
            # 1. Hidden costs
            if re.search(r'(\$\d+|\bfee\b|\bcharge\b|\bsurcharge\b|\bpenalty fee\b)', line, re.I):
                if len(hidden_costs) < 4:
                    hidden_costs.append({
                        "text": line,
                        "explanation": "This rule adds an extra fee or surprise money you will have to pay.",
                        "risk_level": "High" if ("$" in line or "fee" in line.lower()) else "Medium"
                    })
            # 2. Privacy risks
            elif re.search(r'\b(track|location|third-party|cookie|retention|indefinitely|sell|marketing)\b', line, re.I):
                if len(privacy_risks) < 4:
                    privacy_risks.append({
                        "text": line,
                        "explanation": "The company may keep, watch, or share your private information with other people.",
                        "risk_level": "High" if "sell" in line.lower() or "indefinitely" in line.lower() else "Medium"
                    })
            # 3. Cancellation penalties
            elif re.search(r'\b(cancel|terminat|non-refundable|refund restriction|notice period)\b', line, re.I):
                if len(cancellation) < 4:
                    cancellation.append({
                        "text": line,
                        "explanation": "If you want to stop using the service, they might charge you a penalty or keep all your money.",
                        "risk_level": "High" if "non-refundable" in line.lower() or "fee" in line.lower() else "Medium"
                    })
            # 4. Act of God / Liability
            elif re.search(r'\b(force majeure|act of god|not liable|limited liability|as-is|disaster|pandemic)\b', line, re.I):
                if len(act_of_god) < 4:
                    act_of_god.append({
                        "text": line,
                        "explanation": "If something goes wrong or bad events happen, the company promises not to take the blame.",
                        "risk_level": "Medium"
                    })

        summary = f"Identified {len(hidden_costs)} cost items, {len(privacy_risks)} privacy concerns, and {len(cancellation)} cancellation penalties in this agreement."

        return {
            "hidden_costs": hidden_costs,
            "privacy_risks": privacy_risks,
            "cancellation_penalties": cancellation,
            "act_of_god": act_of_god,
            "summary": summary
        }

    def _create_fallback_response(self, text: str) -> Dict:
        """Create fallback response structure"""
        return self._create_heuristic_analysis(text)
    
    def _create_empty_response(self) -> Dict:
        """Create empty response structure"""
        return {
            "hidden_costs": [],
            "privacy_risks": [],
            "cancellation_penalties": [],
            "act_of_god": [],
            "summary": "No specific clauses found."
        }
    
    def explain_simple(self, complex_text: str) -> str:
        """
        Simplify complex legal text into 5th-grade English
        """
        prompt = f"""Explain this legal text in very simple English, as if you're explaining to a 5th grader (10-year-old child).
Use short sentences, simple words, and everyday examples.

Legal text: {complex_text}

Simple explanation:"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                max_tokens=500
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            print(f"Error simplifying text: {str(e)}")
            return "Error simplifying this text."
