import os
import shlex

def speak(text, lang='en'):
    """
    Takes string 'text' and plays it aloud using MacOS native hardware voices.
    Using 'Vani' for pure Tamil script and 'Rishi' (Indian English) for English.
    """
    try:
        # Sanitize for bash injection (critical since we are passing to a shell command)
        clean_text = shlex.quote(text)
        
        # Check if the text contains Tamil Unicode characters
        has_tamil = any('\u0B80' <= c <= '\u0BFF' for c in text)
        voice_engine = 'Vani' if has_tamil else 'Rishi'
        
        # Execute natively on Mac hardware! 0 latency, 100% offline.
        os.system(f"say -v '{voice_engine}' {clean_text}")
        
    except Exception as e:
        print(f"[{e}]") # Silent fail if voice fails
