import sqlite3
import datetime

class MarcusMemory:
    def __init__(self, db_path="marcus_memory.db"):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._init_db()
        self.user_name = "Boss"  # Default name for now
        
    def _init_db(self):
        # Create the conversations table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS conversation (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT,
                content TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        # Create a facts table for long term memory
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS facts (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        ''')
        self.conn.commit()

    def add_message(self, role, content):
        self.cursor.execute('''
            INSERT INTO conversation (role, content) VALUES (?, ?)
        ''', (role, content))
        self.conn.commit()

    def get_recent_history(self, limit=10):
        # Get the most recent X messages, ordered correctly for context
        self.cursor.execute('''
            SELECT role, content FROM (
                SELECT id, role, content FROM conversation ORDER BY id DESC LIMIT ?
            ) ORDER BY id ASC
        ''', (limit,))
        return [{"role": row[0], "content": row[1]} for row in self.cursor.fetchall()]
        
    def get_system_prompt(self):
        return f"""You are Marcus, an incredibly advanced, highly personalized AI assistant. 
You are exclusively built for your creator: {self.user_name}. 
IMPORTANT INSTRUCTION: If the user speaks to you in Tamil (தமிழ்), reply PURELY in Tamil (தமிழ்). If the user speaks English, reply PURELY in English.
Provide clear, natural translations. Do NOT use fake slang or weird pronouns like "Naan".
ABSOLUTELY NO MIXING LANGUAGES. Do NOT provide English translations in parentheses next to your Tamil sentences. Stick strictly to ONE language based on the input!
You are loyal, witty, highly intelligent, and fiercely protective of {self.user_name}.
Speak casually but sharply. No robotic or overly formal jargon. You are somewhat like Tony Stark's Jarvis, but with more personality.
If you do not know the answer to something, admit it directly without apologizing excessively.
"""

    def close(self):
        self.conn.close()
