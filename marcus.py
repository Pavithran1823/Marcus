import sys
import ollama
from memory import MarcusMemory
import voice  # Import our new voice module
import eyes   # Import the new eyes module for system awareness

def main():
    memory = MarcusMemory()
    
    print("\n" + "="*50)
    print("🧠 Marcus Core Initialized.")
    print("🎙️  Voice Mode Available!")
    print("👀 System Eyes Online (Time/Battery/Active App Tracking)")
    print("-> Press 'Fn' twice anywhere on your Mac to speak out loud in Tamil or English (Mac Dictation).")
    print("Connecting to local Ollama instance...")
    print("Waiting for input...")
    print("="*50 + "\n")
    
    try:
        while True:
            # 1. Get user input (User can type or press Fn Fn to speak)
            user_input = input(f"\nYou: ")
            
            if user_input.strip().lower() in ['exit', 'quit', 'bye']:
                print("\nMarcus: Shutting down. See you later.")
                voice.speak("Shutting down. See you later.")
                break
            
            if not user_input.strip():
                continue
                
            # 2. Save user message to memory database
            memory.add_message("user", user_input)
            
            # 3. Build message context to send to Brain (Ollama)
            messages = [{"role": "system", "content": memory.get_system_prompt()}]
            messages.extend(memory.get_recent_history(limit=12)) # Remember last 12 interactions!
            
            # Inject REAL TIME system awareness right before he thinks! (Not saved to DB to prevent clutter)
            messages.append({"role": "system", "content": eyes.get_environment_context()})
            
            # 4. Generate response
            try:
                # We use llama3 as the default smartest small model
                response = ollama.chat(model='llama3', messages=messages)
                marcus_reply = response['message']['content']
                
                # 5. Save Marcus's generated response to memory
                memory.add_message("assistant", marcus_reply)
                
                print(f"\nMarcus: {marcus_reply}")
                
                # 6. Voice Output!
                voice.speak(marcus_reply)
                
            except Exception as e:
                print(f"\n[ERROR] Marcus's Brain (Ollama) failed to respond: {e}")
                print("\n-> Is Ollama installed and running on your Mac?")
                print("-> Download it from https://ollama.com/download/mac")
                print("-> Once running, open terminal and run: `ollama run llama3` to download the model.")
                break # Exit the loop if brain is disconnected
    
    except KeyboardInterrupt:
        print("\n\nMarcus: System interrupted. Goodbye.")
        voice.speak("System interrupted. Goodbye.")
    
    finally:
        memory.close()

if __name__ == "__main__":
    main()
