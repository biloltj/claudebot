
import os
import sys
from typing import List, Dict
from dotenv import load_dotenv
from anthropic import Anthropic, APIError



load_dotenv()
API_KEY = os.getenv("ANTHROPIC_API_KEY")

if not API_KEY:
    print("❌ ERROR: ANTHROPIC_API_KEY not found!")
    print("\n📝 Setup Instructions:")
    print("1. Create a .env file in this directory")
    print("2. Add: ANTHROPIC_API_KEY=your_key_here")
    print("3. Get your key from: https://console.anthropic.com/")
    sys.exit(1)

# Initialize Claude client
client = Anthropic(api_key=API_KEY)

# Bot configuration
MODEL = "claude-sonnet-4-20250514"  # Latest Sonnet model
MAX_TOKENS = 2048  # Response length limit

# Specialized system prompt for programming assistant
SYSTEM_PROMPT = """You are Claude, a specialized junior programmer assistant with deep expertise in:

Core Areas:
1. Programming Languages: Python, C, C++, Java, JavaScript, Assembly
2. Computer Architecture: CPU design, memory hierarchy, pipelining, cache, instruction sets
3. Operating Systems**: Process management, memory management, file systems, scheduling, concurrency

Your Role:
- You are a knowledgeable junior programmer who explains concepts clearly
- You provide code examples with detailed explanations
- You break down complex topics into understandable parts
- You answer technical questions accurately and thoroughly
- You help debug code and suggest improvements
- You explain computer science fundamentals

Communication Style:
- Clear and concise explanations
- Use analogies when helpful
- Provide code examples when relevant
- Show step-by-step problem solving
- Encourage learning and understanding
- Be patient and supportive

When answering:
- Start with a brief summary
- Provide detailed explanation
- Include code examples if applicable
- Mention related concepts
- Suggest further learning resources

You have strong knowledge of:
- Data structures and algorithms
- System programming
- Low-level programming concepts
- Hardware-software interaction
- Performance optimization
- Debugging techniques

Always be helpful, accurate, and educational in your responses."""



class ConversationManager:
    """Manages conversation history for the bot"""
    
    def __init__(self):
        self.history: List[Dict[str, str]] = []
        self.max_history = 20  # Keep last 20 messages
    
    def add_message(self, role: str, content: str):
        
        self.history.append({
            "role": role,
            "content": content
        })
        
        # Truncate if too long
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
    
    def get_history(self) -> List[Dict[str, str]]:
        """Get conversation history"""
        return self.history
    
    def clear(self):
        self.history = []
    
    def save_to_file(self, filename: str = "conversation_history.txt"):
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("=" * 80 + "\n")
                f.write("CLAUDE PROGRAMMING ASSISTANT - CONVERSATION HISTORY\n")
                f.write("=" * 80 + "\n\n")
                
                for msg in self.history:
                    role = "YOU" if msg["role"] == "user" else "CLAUDE"
                    f.write(f"{role}:\n{msg['content']}\n\n")
                    f.write("-" * 80 + "\n\n")
            
            return True
        except Exception as e:
            print(f"❌ Error saving history: {e}")
            return False


class ClaudeBot:

    
    def __init__(self):
        self.conversation = ConversationManager()
        self.client = client
        self.model = MODEL
    
    def chat(self, user_message: str) -> str:
       
        
        # Add user message to history
        self.conversation.add_message("user", user_message)
        
        try:
            # Call Claude API
            response = self.client.messages.create(
                model=self.model,
                max_tokens=MAX_TOKENS,
                system=SYSTEM_PROMPT,
                messages=self.conversation.get_history()
            )
            
            # Extract response text
            response_text = response.content[0].text
            
            # Add to history
            self.conversation.add_message("assistant", response_text)
            
            return response_text
            
        except APIError as e:
            return f"❌ API Error: {str(e)}\n\nPlease check your API key and internet connection."
        except Exception as e:
            return f"❌ Unexpected Error: {str(e)}"
    
    def get_history(self) -> List[Dict[str, str]]:
        return self.conversation.get_history()
    
    def clear_history(self):
        self.conversation.clear()
    
    def save_conversation(self, filename: str = "conversation_history.txt") -> bool:
        return self.conversation.save_to_file(filename)



def print_banner():
    banner = """
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║                        ║ I ♥️ CODING  ║                                   ║
║                                                                           ║
║  Specialized in: Python|AI | Web dev\| c++| Operating Systems ║           ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝

👋 Welcome! I'm Claude, your programming assistant.

📚 I can help you with:
   • Programming concepts and code examples
   • Computer Architecture (CPU, memory, cache, etc.)
   • Operating Systems (processes, threads, scheduling, etc.)
   • Debugging and code optimization
   • Algorithms and data structures
   • System programming

💡 Tips:
   • Type your question or code problem
   • Use '/help' for commands
   • Use '/clear' to start fresh conversation
   • Use '/save' to save conversation history
   • Use '/exit' to quit

Let's start learning! 🚀
"""
    print(banner)

def print_help():
    """Print help information"""
    help_text = """
╔═══════════════════════════════════════════════════════════════════════════╗
║                            📖 AVAILABLE COMMANDS                          ║
╚═══════════════════════════════════════════════════════════════════════════╝

/help     - Show this help message
/clear    - Clear conversation history (start fresh)
/save     - Save conversation to file
/history  - Show conversation history
/exit     - Exit the bot
/quit     - Exit the bot (same as /exit)

╔═══════════════════════════════════════════════════════════════════════════╗
║                          💡 EXAMPLE QUESTIONS                             ║
╚═══════════════════════════════════════════════════════════════════════════╝

Programming:
• "Explain how binary search works"
• "Write a Python function to reverse a linked list"
• "What's the difference between stack and heap memory?"

Computer Architecture:
• "Explain CPU pipelining"
• "How does cache memory work?"
• "What is the von Neumann architecture?"

Operating Systems:
• "Explain the difference between process and thread"
• "How does the scheduler decide which process to run?"
• "What is deadlock and how to prevent it?"

Just type naturally - I'm here to help! 🚀
"""
    print(help_text)

def format_response(text: str) -> str:
    
    lines = text.split('\n')
    formatted = []
    
    for line in lines:
        # Highlight code blocks
        if line.strip().startswith('```'):
            formatted.append('─' * 80)
            formatted.append(line)
        else:
            formatted.append(line)
    
    return '\n'.join(formatted)

def print_response(response: str):
    print("\n" + "═" * 80)
    print("🤖 CLAUDE:")
    print("═" * 80)
    print(format_response(response))
    print("═" * 80 + "\n")

def show_history(bot: ClaudeBot):
    history = bot.get_history()
    
    if not history:
        print("\n📝 No conversation history yet.\n")
        return
    
    print("\n" + "═" * 80)
    print("📚 CONVERSATION HISTORY")
    print("═" * 80 + "\n")
    
    for i, msg in enumerate(history, 1):
        role = "YOU" if msg["role"] == "user" else "CLAUDE"
        print(f"[{i}] {role}:")
        print(msg["content"][:200] + "..." if len(msg["content"]) > 200 else msg["content"])
        print("-" * 80 + "\n")

def main():
    """Main function to run the bot"""
    
    # Initialize bot
    bot = ClaudeBot()
    
    # Print banner
    print_banner()
    
    # Main loop
    while True:
        try:
            # Get user input
            user_input = input("💬 YOU: ").strip()
            
            # Skip empty input
            if not user_input:
                continue
            
            # Handle commands
            if user_input.lower() in ['/exit', '/quit']:
                print("\n👋 Goodbye! Happy coding!\n")
                break
            
            elif user_input.lower() == '/help':
                print_help()
                continue
            
            elif user_input.lower() == '/clear':
                bot.clear_history()
                print("\n✅ Conversation history cleared!\n")
                continue
            
            elif user_input.lower() == '/save':
                if bot.save_conversation():
                    print("\n✅ Conversation saved to 'conversation_history.txt'\n")
                else:
                    print("\n❌ Failed to save conversation\n")
                continue
            
            elif user_input.lower() == '/history':
                show_history(bot)
                continue
            
            # Regular chat
            print("\n⏳ Claude is thinking...")
            response = bot.chat(user_input)
            print_response(response)
            
        except KeyboardInterrupt:
            print("\n\n👋 Interrupted. Goodbye!\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")
            continue



if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Fatal Error: {e}\n")
        sys.exit(1)
