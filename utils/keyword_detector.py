"""
Keyword Detector for Legal Risk Analysis
Helper module for identifying risk keywords
"""

# Risk keyword mappings
RISK_KEYWORDS = {
    'hidden_costs': {
        'keywords': [
            'fee', 'charge', 'penalty', 'surcharge', 'cost',
            'price', 'bill', 'payment', 'expense', 'additional',
            'extra charges', 'hidden fee', 'undisclosed',
            'processing fee', 'service charge', 'handling fee',
            'late fee', 'cancellation fee', 'setup fee',
            'annual fee', 'monthly fee', 'subscription',
            'upgrade', 'premium', 'paid feature'
        ],
        'context_words': ['cost', 'pay', 'payment', 'money', 'currency', '$', '€', '£']
    },
    
    'privacy_risks': {
        'keywords': [
            'data', 'privacy', 'personal information', 'tracking',
            'cookie', 'analytics', 'third party', '3rd party',
            'share', 'collect', 'process', 'store', 'retain',
            'security breach', 'encryption', 'password',
            'biometric', 'location', 'ip address', 'metadata',
            'marketing', 'advertisement', 'analytics',
            'sell', 'transmit', 'disclose', 'consent'
        ],
        'context_words': ['user', 'customer', 'personal', 'private', 'confidential']
    },
    
    'cancellation_penalties': {
        'keywords': [
            'cancel', 'cancellation', 'terminate', 'termination',
            'refund', 'refundable', 'non-refundable', 'penalty',
            'breach', 'default', 'early termination', 'exit fee',
            'break lease', 'cancel contract', 'withdraw',
            'discontinue', 'cease', 'end', 'null', 'void',
            'obligation', 'liable', 'liable for', 'responsible',
            'remaining balance', 'outstanding', 'unpaid'
        ],
        'context_words': ['end', 'stop', 'leave', 'exit', 'break', 'early']
    },
    
    'act_of_god': {
        'keywords': [
            'force majeure', 'act of god', 'natural disaster',
            'pandemic', 'epidemic', 'war', 'terrorism', 'riot',
            'flood', 'earthquake', 'hurricane', 'tornado',
            'volcanic', 'wildfire', 'avalanche', 'lightning',
            'storm', 'blizzard', 'drought', 'famine',
            'government action', 'law', 'regulation', 'strike',
            'unforeseeable', 'beyond control', 'not responsible',
            'not liable', 'no liability', 'disclaimer',
            'virus', 'disease', 'health emergency',
            'impossible', 'impracticable', 'unforeseen'
        ],
        'context_words': ['liable', 'responsibility', 'not responsible', 'force', 'emergency']
    }
}

class KeywordDetector:
    """Detect risk keywords in legal text"""
    
    @staticmethod
    def find_keywords(text: str, category: str) -> list:
        """
        Find keywords for a specific risk category
        
        Args:
            text: The legal text to search
            category: Risk category (hidden_costs, privacy_risks, etc.)
        
        Returns:
            List of found keywords
        """
        if category not in RISK_KEYWORDS:
            return []
        
        text_lower = text.lower()
        keywords = RISK_KEYWORDS[category]['keywords']
        found = []
        
        for keyword in keywords:
            if keyword.lower() in text_lower:
                found.append(keyword)
        
        return found
    
    @staticmethod
    def has_risk_indicators(text: str, category: str) -> bool:
        """
        Check if text contains risk indicators for a category
        """
        found = KeywordDetector.find_keywords(text, category)
        return len(found) > 0
    
    @staticmethod
    def get_risk_score(text: str, category: str) -> float:
        """
        Get a risk score (0-1) for a category based on keyword density
        """
        text_lower = text.lower()
        text_length = len(text_lower.split())
        
        if text_length == 0:
            return 0.0
        
        keywords = RISK_KEYWORDS[category]['keywords']
        matches = 0
        
        for keyword in keywords:
            matches += text_lower.count(keyword.lower())
        
        # Normalize score
        score = min(1.0, matches / (text_length * 0.1))
        return score
    
    @staticmethod
    def extract_risk_sentences(text: str, category: str, num_sentences: int = 3) -> list:
        """
        Extract sentences containing risk keywords
        """
        if category not in RISK_KEYWORDS:
            return []
        
        keywords = RISK_KEYWORDS[category]['keywords']
        sentences = text.split('.')
        relevant_sentences = []
        
        for sentence in sentences:
            for keyword in keywords:
                if keyword.lower() in sentence.lower():
                    relevant_sentences.append(sentence.strip())
                    break
        
        return relevant_sentences[:num_sentences]

if __name__ == "__main__":
    # Test the detector
    test_text = """
    This service charges a $99 annual fee plus a $50 setup fee.
    We collect your personal data and share it with advertising partners.
    If you cancel in the first year, you'll pay a $200 penalty.
    During pandemics, we are not liable for service interruptions.
    """
    
    detector = KeywordDetector()
    
    for category in RISK_KEYWORDS.keys():
        keywords = detector.find_keywords(test_text, category)
        score = detector.get_risk_score(test_text, category)
        print(f"\n{category.upper()}")
        print(f"  Keywords found: {len(keywords)}")
        print(f"  Risk score: {score:.2%}")
        print(f"  Keywords: {keywords[:3]}")
