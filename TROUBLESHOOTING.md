---
noteId: "f9cb2d20bb0811f08672f5244ab6395e"
tags: []

---

# Troubleshooting Guide

## Syntax Error: "invalid syntax"

### Problem
```
SyntaxError: invalid syntax
```

### Cause
You're using Python 2 instead of Python 3. This agent requires Python 3.6+.

### Solution

**Option 1: Use python3 explicitly**
```bash
python3 agent.py technical -m gemma3:4b
```

**Option 2: Use the wrapper script**
```bash
chmod +x run_agent.sh
./run_agent.sh technical -m gemma3:4b
```

**Option 3: Check your Python version**
```bash
python --version
python3 --version
```

If `python` shows version 2.x, always use `python3`.

**Option 4: Create an alias (permanent fix)**
```bash
# Add to ~/.zshrc or ~/.bashrc
alias python=python3

# Reload shell
source ~/.zshrc
```

---

## Cannot Connect to Ollama

### Problem
```
❌ Cannot connect to Ollama at http://localhost:11434
```

### Solution

**Start Ollama:**
```bash
ollama serve
```

Keep this terminal running while using the agent.

**Verify Ollama is running:**
```bash
curl http://localhost:11434/api/tags
```

---

## Model Not Found

### Problem
```
⚠️ Model 'gemma3:4b' not found
```

### Solution

**Pull the model:**
```bash
ollama pull gemma3:4b
```

**List available models:**
```bash
ollama list
# or
python3 agent.py --list-models
```

**Use interactive selector:**
```bash
python3 model_selector.py
```

---

## Import Error: feedparser

### Problem
```
Import "feedparser" could not be resolved
ModuleNotFoundError: No module named 'feedparser'
```

### Solution

**Install dependencies:**
```bash
pip3 install -r requirements.txt
```

**Or install individually:**
```bash
pip3 install feedparser requests beautifulsoup4 schedule
```

**If using virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
pip install -r requirements.txt
```

---

## Slow Generation / Hangs

### Problem
Agent hangs or generates very slowly

### Causes & Solutions

**1. Model too large for your system**
- `gpt-oss:20b` needs ~16GB RAM
- `llama3.1:70b` needs ~40GB RAM

**Solution:** Use smaller model
```bash
python3 agent.py technical -m llama3.1:8b
python3 agent.py technical -m mistral:7b
```

**2. First-time load**
- First run loads model into memory (slow)
- Subsequent runs are faster

**Solution:** Wait for first run to complete

**3. System under load**
- Other apps using CPU/RAM

**Solution:** Close other applications

---

## No Recent News Found

### Problem
```
❌ No recent news found.
```

### Solutions

**1. Increase time window:**
```python
# Edit agent.py main() function
result = agent.run(hours=48, style=style)  # Changed from 24 to 48
```

**2. Check RSS feeds:**
```bash
# Test feed manually
curl -I https://feeds.feedburner.com/TheHackersNews
```

**3. Check internet connection:**
```bash
ping google.com
```

---

## Generated Post is Generic/Poor Quality

### Problem
Post lacks specific details or sounds generic

### Solutions

**1. Use larger model:**
```bash
# Better quality with larger models
python3 agent.py thought-leader -m llama3.1:70b
```

**2. Edit the post:**
- Always review and personalize
- Add your own insights
- Include specific examples from your experience

**3. Adjust temperature (advanced):**
```python
# Edit agent.py, in generate_linkedin_post():
post = self.call_ollama(prompt, system_prompt, temperature=0.9)  # Higher = more creative
```

---

## Permission Denied (run_agent.sh)

### Problem
```
zsh: permission denied: ./run_agent.sh
```

### Solution
```bash
chmod +x run_agent.sh
./run_agent.sh
```

---

## Model Changed But Still Using Old One

### Problem
You changed model but agent still uses the old one

### Solution

**Verify model selection:**
```bash
python3 agent.py thought-leader --model gemma3:4b
```

The agent will print:
```
🎯 Configuration:
  Style: thought-leader
  Model: gemma3:4b
```

Make sure this shows your desired model.

---

## Scheduled Agent Not Running

### Problem
`scheduled_agent.py` doesn't run at scheduled time

### Solutions

**1. Keep the script running:**
```bash
python3 scheduled_agent.py
```
Don't close this terminal. It needs to stay open.

**2. Use system scheduler instead:**

**macOS (launchd):**
Create `~/Library/LaunchAgents/com.cybersecurity.agent.plist`:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.cybersecurity.agent</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>/Users/kali/Codes/AI_Agent/agent.py</string>
        <string>thought-leader</string>
    </array>
    <key>StartCalendarInterval</key>
    <dict>
        <key>Hour</key>
        <integer>9</integer>
        <key>Minute</key>
        <integer>0</integer>
    </dict>
</dict>
</plist>
```

Load it:
```bash
launchctl load ~/Library/LaunchAgents/com.cybersecurity.agent.plist
```

**Linux (cron):**
```bash
crontab -e

# Add line:
0 9 * * * /usr/bin/python3 /Users/kali/Codes/AI_Agent/agent.py thought-leader
```

---

## Output Files Not Created

### Problem
No `output_*.json` or `linkedin_post_*.txt` files created

### Solutions

**1. Check for errors:**
- Look at terminal output for error messages

**2. Check write permissions:**
```bash
cd /Users/kali/Codes/AI_Agent
touch test.txt
rm test.txt
```

**3. Check disk space:**
```bash
df -h
```

---

## AI Image Prompts Not Working

### Problem
Image generation tools don't produce good results

### Solutions

**1. Try different prompts:**
- The agent generates 3 prompts
- Try all 3 in your image tool

**2. Simplify the prompt:**
- Remove technical jargon
- Focus on visual elements
- Add "professional" or "corporate style"

**3. Use different image tool:**
- DALL-E 3 (best for text understanding)
- Midjourney (best for artistic style)
- Stable Diffusion (most customizable)

**4. Edit the prompt:**
```
Original:
"Professional 3D isometric illustration of..."

Simplified:
"A professional digital shield protecting servers, blue and white colors, corporate style"
```

---

## Test Your Setup

Run this test script:
```bash
python3 test_syntax.py
```

This will check:
- ✅ Python version
- ✅ Import capability
- ✅ Basic agent functionality
- ✅ Ollama connection (if running)

---

## Still Having Issues?

### Debug Steps

**1. Check Python version:**
```bash
python3 --version
# Should be 3.6 or higher
```

**2. Check dependencies:**
```bash
pip3 list | grep -E "feedparser|requests|schedule"
```

**3. Check Ollama:**
```bash
ollama list
ollama serve  # In separate terminal
```

**4. Run with verbose output:**
```bash
python3 -v agent.py thought-leader 2>&1 | tee debug.log
```

**5. Test minimal example:**
```python
# test_minimal.py
from agent import CyberSecurityNewsAgent

agent = CyberSecurityNewsAgent(model="gemma3:4b")
print(f"Agent created with model: {agent.model}")
print(f"Ollama URL: {agent.ollama_url}")
```

```bash
python3 test_minimal.py
```

---

## Getting Help

Include this information when asking for help:

```bash
# System info
uname -a
python3 --version
pip3 --version

# Ollama info
ollama --version
ollama list

# Error message
python3 agent.py technical -m gemma3:4b 2>&1
```

---

**Most common issue:** Using `python` instead of `python3`

**Quick fix:** Always use `python3` or create the alias!
