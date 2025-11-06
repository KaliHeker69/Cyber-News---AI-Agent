---
noteId: "dac9f880bb0711f08672f5244ab6395e"
tags: []

---

# Quick Reference Card

## 🚀 Commands

```bash
# Start Ollama (Terminal 1)
ollama serve

# Run agent (Terminal 2) - Use python3 explicitly
python3 agent.py                 # Default: thought-leader style, gpt-oss:20b
python3 agent.py short           # Quick & punchy (40-140 words)
python3 agent.py thought-leader  # Strategic insights (150-350 words)
python3 agent.py technical       # Engineering focus (80-220 words)
python3 agent.py personal-story  # Personal experience (60-180 words)

# Use different model
python3 agent.py technical --model gemma3:4b
python3 agent.py thought-leader -m llama3.1:70b

# List available models
python3 agent.py --list-models

# Interactive model selector
python3 model_selector.py

# Scheduled automation
python3 scheduled_agent.py       # Runs daily at 9 AM

# Or use wrapper script (auto-detects python3)
chmod +x run_agent.sh
./run_agent.sh thought-leader --model gemma3:4b
```

## 📝 Post Styles at a Glance

| Style | Words | When to Use |
|-------|-------|-------------|
| **short** | 40-140 | Breaking news, hot takes |
| **thought-leader** | 150-350 | Weekly insights, trends |
| **technical** | 80-220 | Deep dives, engineers |
| **personal-story** | 60-180 | Lessons learned, relatable |

## 🎨 AI Image Tools

- **DALL-E 3** → https://openai.com/dall-e-3
- **Midjourney** → https://midjourney.com
- **Stable Diffusion** → https://stability.ai
- **Leonardo.AI** → https://leonardo.ai
- **Adobe Firefly** → https://firefly.adobe.com

## 📁 Output Files

```
output_TIMESTAMP.json          # Complete data (JSON)
linkedin_post_TIMESTAMP.txt    # Post + image prompts (text)
```

## 🔧 Setup Checklist

- [ ] Install Ollama: `curl https://ollama.ai/install.sh | sh`
- [ ] Pull model: `ollama pull gpt-oss:20b`
- [ ] Install deps: `pip install -r requirements.txt`
- [ ] Start Ollama: `ollama serve`
- [ ] Run agent: `python agent.py`

## 🛡️ Safety Rules

✅ Safe to generate:
- High-level security concepts
- Mitigation strategies
- Industry trends and insights
- Tool recommendations (general)

❌ Never generates:
- Exploit code or PoCs
- Step-by-step attack instructions
- Credentials or PII
- Specific vulnerability details

## 📊 Typical Workflow

1. **Start Ollama** → `ollama serve`
2. **Run Agent** → `python agent.py thought-leader`
3. **Review Output** → Check terminal for post
4. **Generate Image** → Use one of 3 prompts in DALL-E/Midjourney
5. **Copy Post** → From `linkedin_post_TIMESTAMP.txt`
6. **Post to LinkedIn** → With generated image

## ⏰ Scheduling Options

```python
# Edit scheduled_agent.py

# Daily at 9 AM
schedule.every().day.at("09:00").do(lambda: run_agent_job("thought-leader"))

# Every Monday at 9 AM
schedule.every().monday.at("09:00").do(lambda: run_agent_job("technical"))

# Every 6 hours
schedule.every(6).hours.do(lambda: run_agent_job("short"))
```

## 🔍 News Sources

Current RSS feeds:
- The Hacker News
- Krebs on Security
- Bleeping Computer
- Dark Reading

## 🎯 Pro Tips

1. **Style mixing:** Use different styles throughout the week
2. **Peak times:** Post at 8-10 AM, 12-2 PM, or 5-7 PM
3. **Image variety:** Try all 3 prompts to find best visual
4. **Personalize:** Always add your own insights to generated posts
5. **Engage:** Respond to comments using insights from the analysis

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| "Cannot connect to Ollama" | Run `ollama serve` |
| "Model not found" | Run `ollama pull gpt-oss:20b` |
| Slow generation | Normal for first run; 16GB+ RAM recommended |
| No recent news | Try `hours=48` for longer window |
| Post too generic | Edit and add personal insights |

## 📞 Documentation

- **Full docs:** `README.md`
- **Detailed guide:** `USAGE_GUIDE.md`
- **This card:** `QUICK_REFERENCE.md`

---

**Keep this card handy for daily use! 📌**
