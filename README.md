# Cybersecurity News Agent - Local LLM

A fully local agentic AI system that fetches the latest cybersecurity news and generates LinkedIn posts using Ollama with the `gpt-oss:20b` model.

## 🎯 Features

- ✅ **100% Local** - No cloud APIs, complete privacy
- 🔍 **Multi-source News Fetching** - Aggregates from top cybersecurity news sources
- 🤖 **AI-Powered Analysis** - Uses local LLM to identify top stories
- 📝 **Professional LinkedIn Posts** - 4 styles: short, thought-leader, technical, personal-story
- 🛡️ **Built-in Safety Rules** - Never generates exploit code or dangerous content
- 🎨 **AI Image Generation Prompts** - 3 prompts per post for DALL-E, Midjourney, Stable Diffusion
- 💾 **Auto-save Results** - Saves analysis, posts, and image prompts with timestamps
- ⏰ **Scheduled Runs** - Optional daily automation

## 📋 Requirements

### 1. Install Ollama

**macOS:**
```bash
curl https://ollama.ai/install.sh | sh
```

Or download from: https://ollama.ai

### 2. Pull the Model

```bash
ollama pull gpt-oss:20b
```

### 3. Verify Installation

```bash
ollama list
```

You should see `gpt-oss:20b` in the list.

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Quick Start

### Start Ollama Server

```bash
ollama serve
```

Keep this terminal running.

### Run the Agent

In a new terminal:

```bash
cd /Users/kali/Codes/AI_Agent

# Default style (thought-leader) with default model (gpt-oss:20b)
python agent.py

# Specify a style
python agent.py short           # 40-140 words, quick & punchy
python agent.py thought-leader  # 150-350 words, strategic insights (default)
python agent.py technical       # 80-220 words, engineering focus
python agent.py personal-story  # 60-180 words, relatable experiences

# Use a different model
python agent.py thought-leader --model llama3.1:70b
python agent.py technical -m mistral:7b

# List available models
python agent.py --list-models
```

## 📖 How It Works

### Architecture

```
┌─────────────────────┐
│   RSS News Feeds    │
│  (4 Cyber Sources)  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   News Fetcher      │ ← Fetch last 24h
│   (Agent Step 1)    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Ollama LLM         │
│  gpt-oss:20b        │ ← Analyze & Extract
│  (Agent Step 2)     │   Top 3 Stories
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Ollama LLM         │
│  gpt-oss:20b        │ ← Generate LinkedIn
│  (Agent Step 3)     │   Post
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Save & Display     │
│  - JSON output      │
│  - Text file        │
│  - Terminal preview │
└─────────────────────┘
```

### Workflow

1. **News Fetching** (Agent Step 1)
   - Parses RSS feeds from 4 major cybersecurity sources
   - Filters news from last 24 hours
   - Extracts titles, summaries, links, and timestamps

2. **Analysis** (Agent Step 2)
   - Sends news to local Ollama LLM
   - Model: `gpt-oss:20b`
   - Identifies top 3 most important stories
   - Extracts technical details and implications

3. **LinkedIn Post Generation** (Agent Step 3)
   - Professional prompt with built-in safety rules
   - 4 styles: short, thought-leader, technical, personal-story
   - Optimized formatting for LinkedIn engagement
   - Adds relevant hashtags and strategic emojis
   - Includes strong call-to-action

4. **AI Image Prompt Generation** (Agent Step 4)
   - Generates 3 different image prompts
   - Compatible with DALL-E, Midjourney, Stable Diffusion
   - Professional cybersecurity visual themes
   - Ready to copy and paste into image generators

5. **Output**
   - Displays in terminal
   - Saves to JSON file: `output_TIMESTAMP.json`
   - Saves post + image prompts to text: `linkedin_post_TIMESTAMP.txt`

## 📁 Output Files

### JSON Output
```json
{
  "timestamp": "20251106_143022",
  "news_count": 15,
  "news_items": [...],
  "analysis": "...",
  "linkedin_post": "..."
}
```

### Text File
```
======================================================================
LINKEDIN POST
======================================================================

[Your professionally formatted post]

======================================================================
AI IMAGE PROMPTS
======================================================================

PROMPT 1: [Detailed image prompt for DALL-E/Midjourney]
PROMPT 2: [Alternative visual approach]
PROMPT 3: [Another creative angle]
```

## ⏰ Scheduled Automation

Run the agent daily at 9:00 AM:

```bash
python scheduled_agent.py
```

To customize the schedule, edit `scheduled_agent.py`:

```python
# Run every day at 2:00 PM
schedule.every().day.at("14:00").do(run_agent_job)

# Run every 6 hours
schedule.every(6).hours.do(run_agent_job)

# Run every Monday at 9:00 AM
schedule.every().monday.at("09:00").do(run_agent_job)
```

## 🔧 Configuration

### Change News Sources

Edit `agent.py`:

```python
self.news_sources = [
    "https://feeds.feedburner.com/TheHackersNews",
    "https://krebsonsecurity.com/feed/",
    # Add your sources here
]
```

### Change Time Window

Fetch news from last 48 hours:

```python
agent.run(hours=48)
```

### Use Different Model

You can use any Ollama model:

```bash
# List available models
python agent.py --list-models

# Use specific model
python agent.py thought-leader --model llama3.1:70b

# Interactive model selector
python model_selector.py

# Test a model before using
python model_selector.py --test llama3.1:8b
```

**Recommended Models:**
- `gpt-oss:20b` - Balanced (default)
- `llama3.1:70b` - Excellent quality, longer content
- `llama3.1:8b` - Fast, good for quick posts
- `mistral:7b` - Efficient and capable
- `qwen2.5:32b` - Strong reasoning

### Adjust Temperature

For more creative posts:

```python
# In agent.py, generate_linkedin_post() method
post = self.call_ollama(prompt, system_prompt, temperature=0.9)
```

## 📊 Current News Sources

1. **The Hacker News** - Latest hacking news
2. **Krebs on Security** - In-depth investigations
3. **Bleeping Computer** - Tech & security news
4. **Dark Reading** - Enterprise security

## 🐛 Troubleshooting

### "Cannot connect to Ollama"

Make sure Ollama is running:
```bash
ollama serve
```

### "Model not found"

Pull the model:
```bash
ollama pull gpt-oss:20b
```

### Slow Generation

- The `gpt-oss:20b` model requires significant RAM (16GB+)
- First run may be slow as model loads
- Consider using a smaller model like `gpt-oss:7b` if needed

### No Recent News

Try increasing the time window:
```bash
python -c "from agent import CyberSecurityNewsAgent; CyberSecurityNewsAgent().run(hours=48)"
```

## 🎨 Customization Ideas

1. **Add More Sources** - Include specialized feeds (malware analysis, CTF, etc.)
2. **Multi-Language Support** - Generate posts in different languages
3. **Twitter Integration** - Also generate Twitter/X threads
4. **Email Digest** - Send results via email
5. **Web UI** - Build a simple Flask interface
6. **Sentiment Analysis** - Track industry sentiment trends
7. **Topic Clustering** - Group similar stories together

## 📝 Example Output

```
🤖 CYBERSECURITY NEWS AGENT - LOCAL LLM (Ollama)
======================================================================
✅ Connected to Ollama. Model 'gpt-oss:20b' is available.

🔍 Fetching cybersecurity news from the last 24 hours...
✅ Found 12 recent news items

📰 Top News Items:
  1. Critical Zero-Day in Chrome Browser...
  2. New Ransomware Group Targets Healthcare...
  3. Microsoft Patches 89 Vulnerabilities...

🤖 Analyzing news with local LLM...
✅ Analysis complete

======================================================================
📊 ANALYSIS:
======================================================================
[Analysis appears here...]

✍️  Generating LinkedIn post with local LLM...
✅ LinkedIn post generated

======================================================================
📝 GENERATED LINKEDIN POST:
======================================================================
[Your LinkedIn post appears here...]
======================================================================

💾 Output saved to: output_20251106_143022.json
📝 LinkedIn post saved to: linkedin_post_20251106_143022.txt
```

## �️ Safety Features

The agent includes comprehensive safety rules:

- ❌ **Never generates:** Exploit code, attack instructions, active vulnerability PoCs, credentials, or PII
- ✅ **Always provides:** High-level concepts, mitigation strategies, responsible disclosure focus
- 🎯 **Professional tone:** Suitable for CISOs, engineers, and security professionals

## 🎨 AI Image Generation Workflow

1. **Run the agent** - generates 3 image prompts automatically
2. **Choose your tool:**
   - DALL-E 3 (OpenAI)
   - Midjourney (Discord)
   - Stable Diffusion (Local or cloud)
   - Leonardo.AI
   - Adobe Firefly
3. **Copy a prompt** from the output
4. **Generate image** in your chosen tool
5. **Download and attach** to LinkedIn post

Example prompt:
```
Professional isometric 3D illustration of a digital fortress with 
glowing blue shields protecting servers, red warning symbols 
representing threats, cinematic lighting, corporate tech aesthetic, 
4K quality, trending on Artstation
```

## 📖 Post Styles Guide

| Style | Length | Best For | Key Features |
|-------|--------|----------|--------------|
| **short** | 40-140 words | Breaking news, quick updates | Hook + 2-4 sentences + CTA |
| **thought-leader** | 150-350 words | Strategic insights, trends | Headline + paragraphs + framework |
| **technical** | 80-220 words | Engineers, deep dives | Metrics + methods + mitigation |
| **personal-story** | 60-180 words | Lessons learned, experiences | Scene + challenge + lesson |

See `USAGE_GUIDE.md` for detailed examples and best practices.

## �🚀 Next Steps

1. Run the agent: `python agent.py thought-leader`
2. Review the generated post and image prompts
3. Generate an image using one of the prompts
4. Edit post if needed
5. Copy from the text file
6. Post to LinkedIn with image!

## 📄 License

MIT License - Feel free to modify and use for your needs.
