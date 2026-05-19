import re

def caveman_compress(text: str) -> str:
    """
    Ultra-aggressive compression for LLM tokens.
    Removes vowels (except first/last), redundant whitespace, and common stop words.
    """
    if not text:
        return ""
        
    # Standardize whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Common stop words to remove entirely
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'in', 'on', 'at', 'to', 'for', 'with', 'by', 'of', 'at', 'from', 'as'}
    
    words = text.split(' ')
    compressed_words = []
    
    for word in words:
        if word.lower() in stop_words:
            continue
            
        if len(word) > 3:
            # Remove vowels while keeping code structure (like 'def', 'if')
            # But for long text, we strip hard.
            # We preserve common coding keywords
            if word in {'import', 'async', 'await', 'return', 'class'}:
                compressed_words.append(word)
                continue
            
            # Aggressive vowel stripping for long words
            # Keep first letter
            first = word[0]
            rest = word[1:]
            rest = re.sub(r'[aeiouAEIOU]', '', rest)
            compressed_words.append(first + rest)
        else:
            compressed_words.append(word)
            
    return " ".join(compressed_words)
