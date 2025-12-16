# 🤖 Claude Programming Assistant Bot

A specialized command-line AI assistant powered by Claude, focused on helping with Programming, Computer Architecture, and Operating Systems.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Claude](https://img.shields.io/badge/Claude-Sonnet%204-purple.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🎯 Features

- **💬 Interactive CLI Chat**: Clean command-line interface
- **🧠 Specialized Knowledge**: Expert in programming, computer architecture, and OS concepts
- **📝 Conversation History**: Maintains context across multiple questions
- **💾 Save Conversations**: Export chat history to text files
- **🎨 Code Examples**: Provides well-commented code snippets
- **📚 Educational**: Explains concepts clearly with analogies

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/biloltj/claudebot.git
cd claude-programming-bot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up API Key

Create a `.env` file:

```bash
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

Get your API key from: https://console.anthropic.com/

### 4. Run the Bot

```bash
python claude_bot.py
```

## 📋 Requirements

- Python 3.8 or higher
- Anthropic API key (get $5 free credit for new accounts)
- Internet connection

## 💻 Usage

### Basic Commands

```
/help     - Show available commands
/clear    - Clear conversation history
/save     - Save conversation to file
/history  - View conversation history
/exit     - Exit the bot
```

### Example Questions

**Programming:**
```
• "Explain how binary search works"
• "Write a Python function to find duplicates in a list"
• "What's the difference between list and tuple in Python?"
```

**Computer Architecture:**
```
• "Explain CPU pipelining with an example"
• "How does cache memory improve performance?"
• "What is the difference between RISC and CISC?"
```

**Operating Systems:**
```
• "Explain the difference between process and thread"
• "How does the Round Robin scheduling algorithm work?"
• "What causes a deadlock?"
```

## 📸 Screenshots

### Starting the Bot
```
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║              🤖 CLAUDE PROGRAMMING ASSISTANT BOT 🤖                       ║
║                                                                           ║
║  Specialized in: Programming | Computer Architecture | Operating Systems ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝

💬 YOU: Explain how a CPU cache works
```

### Bot Response
```
═══════════════════════════════════════════════════════════════════════════
🤖 CLAUDE:
═══════════════════════════════════════════════════════════════════════════

CPU Cache Explained:

A CPU cache is a small, fast memory that stores frequently accessed data...
[Detailed explanation follows]
═══════════════════════════════════════════════════════════════════════════
```

## 🗂️ Project Structure

```
claude-programming-bot/
├── claude_bot.py              # Main bot script
├── requirements.txt           # Python dependencies
├── .env                       # API keys (you create this)
├── .env.example              # Example env file
├── .gitignore                # Git ignore file
├── README.md                 # This file
├── LICENSE                   # MIT License
└── conversation_history.txt  # Auto-generated chat logs
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file with:

```env
ANTHROPIC_API_KEY=your_claude_api_key_here
```

### Bot Settings

Edit these variables in `claude_bot.py`:

```python
MODEL = "claude-sonnet-4-20250514"  # Claude model
MAX_TOKENS = 2048                   # Response length
MAX_HISTORY = 20                    # Number of messages to remember
```

## 🎓 What the Bot Knows

### Programming Languages
- Python, C, C++, Java, JavaScript
- Assembly language basics
- SQL and database concepts

### Computer Architecture
- CPU architecture and design
- Memory hierarchy (registers, cache, RAM)
- Instruction sets and pipelining
- Cache coherence
- Virtual memory

### Operating Systems
- Process and thread management
- Memory management (paging, segmentation)
- Scheduling algorithms
- Deadlocks and synchronization
- File systems
- Inter-process communication

### Additional Topics
- Data structures and algorithms
- System programming
- Performance optimization
- Debugging techniques

## 🛠️ Development

### Running in Development Mode

```bash
# Install dev dependencies
pip install -r requirements.txt

# Run with verbose output
python claude_bot.py
```

### Testing

```bash
# Test the bot
python claude_bot.py

# Try these test questions:
/help
What is a deadlock?
Explain binary search tree
/save
/exit
```

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Anthropic's Claude API](https://www.anthropic.com/)
- Inspired by the need for accessible programming education
- Thanks to the open-source community

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/claude-programming-bot/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/claude-programming-bot/discussions)
- **Email**: your.email@example.com

## 🔮 Future Enhancements

- [ ] Add code execution feature
- [ ] Syntax highlighting in terminal
- [ ] Multi-language support
- [ ] Voice input/output
- [ ] Web interface
- [ ] Docker container
- [ ] Plugin system

## ⚠️ Disclaimer

This bot uses Claude AI and requires an API key from Anthropic. API usage is subject to Anthropic's pricing and terms of service. New users get $5 free credit.

## 📊 API Costs

Claude Sonnet 4 pricing:
- Input: $3 per million tokens
- Output: $15 per million tokens

Typical usage:
- Simple question: ~$0.001
- Complex explanation: ~$0.005
- Hour of chatting: ~$0.10-0.50

Your $5 free credit = ~1000-5000 questions!

---

Made with ❤️ by [Your Name]

⭐ Star this repo if you find it helpful!
