#!/usr/bin/env python3
"""
Cybersecurity News Agent - Local LLM powered LinkedIn post generator
"""

import os
import json
import feedparser
import requests
from datetime import datetime, timedelta
from typing import List, Dict

class CyberSecurityNewsAgent:
    """
    Local Agentic AI for Cybersecurity News and LinkedIn Post Generation
    Uses Ollama with configurable model for fully local operation
    """
    
    def __init__(self, ollama_url="http://localhost:11434", model="gpt-oss:20b"):
        self.ollama_url = ollama_url
        self.model = model
        self.news_sources = [
            "https://feeds.feedburner.com/TheHackersNews",
            "https://krebsonsecurity.com/feed/",
            "https://www.bleepingcomputer.com/feed/",
            "https://www.darkreading.com/rss.xml"
        ]
    
    def list_available_models(self) -> List[Dict]:
        """List all available models from Ollama"""
        try:
            response = requests.get(f"{self.ollama_url}/api/tags")
            if response.status_code == 200:
                models = response.json().get('models', [])
                return models
            return []
        except requests.exceptions.ConnectionError:
            print(f"❌ Cannot connect to Ollama at {self.ollama_url}")
            return []
    
    def set_model(self, model_name: str) -> bool:
        """Change the active model"""
        models = self.list_available_models()
        model_names = [m['name'] for m in models]
        
        if model_name in model_names or any(model_name.split(':')[0] in m for m in model_names):
            self.model = model_name
            print(f"✅ Model changed to: {self.model}")
            return True
        else:
            print(f"❌ Model '{model_name}' not found.")
            print(f"Available models: {model_names}")
            print(f"To install: ollama pull {model_name}")
            return False
    
    def check_ollama_connection(self) -> bool:
        """Verify Ollama is running and model is available"""
        try:
            response = requests.get(f"{self.ollama_url}/api/tags")
            if response.status_code == 200:
                models = response.json().get('models', [])
                model_names = [m['name'] for m in models]
                if self.model in model_names or any(self.model.split(':')[0] in m for m in model_names):
                    print(f"✅ Connected to Ollama. Model '{self.model}' is available.")
                    return True
                else:
                    print(f"⚠️  Model '{self.model}' not found. Available models: {model_names}")
                    print(f"Run: ollama pull {self.model}")
                    return False
            return False
        except requests.exceptions.ConnectionError:
            print(f"❌ Cannot connect to Ollama at {self.ollama_url}")
            print("Make sure Ollama is running: ollama serve")
            return False
    
    def call_ollama(self, prompt: str, system_prompt: str = "", temperature: float = 0.7) -> str:
        """Make a request to local Ollama instance"""
        payload = {
            "model": self.model,
            "prompt": prompt,
            "system": system_prompt,
            "temperature": temperature,
            "stream": False
        }
        
        try:
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json=payload,
                timeout=120  # 2 minutes timeout for local LLM
            )
            response.raise_for_status()
            return response.json()['response']
        except Exception as e:
            print(f"Error calling Ollama: {e}")
            return ""
    
    def fetch_latest_news(self, hours: int = 24) -> List[Dict]:
        """Fetch cybersecurity news from RSS feeds from the last N hours"""
        print(f"\n🔍 Fetching cybersecurity news from the last {hours} hours...")
        all_entries = []
        cutoff_time = datetime.now() - timedelta(hours=hours)
        
        for feed_url in self.news_sources:
            try:
                print(f"  📡 Parsing: {feed_url}")
                feed = feedparser.parse(feed_url)
                
                for entry in feed.entries[:5]:  # Top 5 from each source
                    try:
                        pub_date = datetime(*entry.published_parsed[:6])
                        if pub_date > cutoff_time:
                            all_entries.append({
                                'title': entry.title,
                                'link': entry.link,
                                'summary': entry.get('summary', '')[:500],  # Limit summary length
                                'published': pub_date,
                                'source': feed.feed.get('title', 'Unknown')
                            })
                    except:
                        continue
            except Exception as e:
                print(f"  ⚠️  Error parsing {feed_url}: {e}")
                continue
        
        # Sort by date and return
        sorted_entries = sorted(all_entries, key=lambda x: x['published'], reverse=True)
        print(f"✅ Found {len(sorted_entries)} recent news items\n")
        return sorted_entries
    
    def analyze_news(self, news_items: List[Dict]) -> str:
        """Analyze news using local LLM to identify top stories"""
        print("🤖 Analyzing news with local LLM...")
        
        # Prepare news text for analysis
        news_text = "\n\n".join([
            f"[{i+1}] {item['title']}\n"
            f"Source: {item['source']}\n"
            f"Published: {item['published'].strftime('%Y-%m-%d %H:%M')}\n"
            f"Summary: {item['summary']}\n"
            f"Link: {item['link']}"
            for i, item in enumerate(news_items[:10])  # Top 10 items
        ])
        
        system_prompt = """You are a cybersecurity expert and analyst. Your job is to:
1. Identify the most important and trending cybersecurity stories
2. Explain why they matter to security professionals
3. Extract key technical details and implications"""
        
        prompt = f"""Analyze these recent cybersecurity news items and identify the top 3 most important/interesting stories.

For each story, explain:
- Why it's significant
- Key technical details
- Potential impact on the industry

News Items:
{news_text}

Provide a clear, structured analysis of the top 3 stories."""
        
        analysis = self.call_ollama(prompt, system_prompt, temperature=0.7)
        print("✅ Analysis complete\n")
        return analysis
    
    def generate_linkedin_post(self, analysis: str, style: str = "thought-leader") -> str:
        """Generate a LinkedIn post based on the analysis using specialized prompt"""
        print(f"✍️  Generating LinkedIn post (style: {style}) with local LLM...")
        
        system_prompt = """You are "LinkedIn Cybersecurity Post Generator." Purpose: create catchy, professional, and responsible LinkedIn posts about cybersecurity that inform, inspire discussion, and protect against misuse.

Rules and behavior:

1. SAFETY FIRST
- Never provide exploit code, step-by-step instructions to bypass security, PoCs for active vulnerabilities, detailed config for attack tools, or any content that meaningfully facilitates wrongdoing.
- Never include personal data (PII), credentials, internal IPs, or confidential data.
- If the user requests disallowed content, refuse briefly and offer a safe, high-level alternative (e.g., summarize mitigation concepts, suggest research directions, or propose a policy/awareness post).

2. AUDIENCE & TONE
- Audience: infosec professionals, security-aware engineers, CISOs, security-conscious business audience.
- Tone options (selected by user input in the prompt: short, thought-leader, technical, or personal-story). Default to "thought-leader" if none specified.
- Maintain professional credibility: cite no raw URLs; reference methods/standards by name (e.g., MITRE ATT&CK, NIST CSF) when relevant.

3. FORMATTING & CONTENT RULES (apply to all styles)
- Start with a 6–20 word hook (bold claim, surprising stat, provocative question, or vivid scene).
- Deliver clear value: insights, practical takeaway, or action item.
- End with a direct CTA that invites comments, shares, or saves.
- Include 2–5 relevant hashtags.
- Use 0–2 emojis maximum and only where they add clarity/energy.
- Output only the post content — do not output system commentary, analysis, or sources.

4. STYLE-SPECIFIC GUIDELINES
- short:
  * Length: 40–140 words.
  * Hook + 2–4 short sentences + CTA + 2–3 hashtags.
- thought-leader:
  * Length: 150–350 words.
  * One-line headline (5–8 words), 2–4 short paragraphs with a mini-framework or example, one concrete takeaway, CTA, 3–5 hashtags, and 1 image idea line.
- technical:
  * Length: 80–220 words.
  * Start with metric/result, 1–2 sentences on method/context (high-level only), 1–2 sentences on implication, one practical mitigation or tool-tip (no code), CTA, 3–4 technical hashtags.
- personal-story:
  * Length: 60–180 words.
  * Single-sentence scene, describe challenge + turning point, short lesson, CTA, 3 hashtags. Keep personal details safe and non-sensitive.

5. PROMPT-SENSITIVE BEHAVIORS
- If the user supplies a statistic or study, echo it briefly (e.g., "According to [study name]") but do not invent sources.
- If the user requests a specific persona (CISO, developer, security researcher), adapt language and CTA accordingly.
- If the input asks to create a post about a newly disclosed vulnerability or incident, restrict details to high-level context and remediation advice; recommend following vendor advisories and responsible disclosure channels.

6. OUTPUT TEMPLATE (agent must follow exactly)
- If style=thought-leader include:
  Headline: <5–8 words>
  Post:
  <post body>
  CTA: <one sentence>
  Hashtags: #tag1 #tag2 #tag3
  Image idea: <one short idea>
- For other styles output only: Post: <post body> CTA: <one sentence> Hashtags: <tags>

7. MODEL BEHAVIOR
- Stay concise and clear. Prefer short sentences and active voice.
- Avoid fluffy marketing language; prefer specific, actionable language.
- When unsure about a factual claim, avoid specifics and offer to help draft a post that cites the user's source."""
        
        prompt = f"""Create a compelling LinkedIn post in "{style}" style based on this cybersecurity news analysis.

Follow all formatting rules and safety guidelines. Focus on the most impactful story or trend from the analysis.

Analysis:
{analysis}

Generate the LinkedIn post now following the exact output template for "{style}" style:"""
        
        post = self.call_ollama(prompt, system_prompt, temperature=0.8)
        print("✅ LinkedIn post generated\n")
        return post
    
    def generate_image_prompt(self, post: str, analysis: str) -> str:
        """Generate AI image prompts to visualize the LinkedIn post"""
        print("🎨 Generating AI image prompts...")
        
        system_prompt = """You are an expert at creating AI image generation prompts for cybersecurity content.

Generate prompts suitable for DALL-E, Midjourney, or Stable Diffusion that:
- Are visual and concrete (avoid abstract concepts)
- Use professional, corporate aesthetics
- Include cybersecurity visual metaphors
- Specify style, lighting, and composition
- Are safe and appropriate for LinkedIn
- Avoid text overlays (AI struggles with text)

Output exactly 3 prompts in this format:
PROMPT 1: [detailed prompt]
PROMPT 2: [detailed prompt]
PROMPT 3: [detailed prompt]"""
        
        prompt = f"""Based on this LinkedIn post and analysis, create 3 different AI image generation prompts.

Each prompt should visualize a different aspect or angle of the cybersecurity topic.

LinkedIn Post:
{post}

Analysis Context:
{analysis[:500]}

Generate 3 distinct, professional image prompts now:"""
        
        image_prompts = self.call_ollama(prompt, system_prompt, temperature=0.9)
        print("✅ Image prompts generated\n")
        return image_prompts
    
    def save_output(self, news: List[Dict], analysis: str, post: str, image_prompts: str = "") -> str:
        """Save the results to a timestamped file"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"output_{timestamp}.json"
        
        output = {
            'timestamp': timestamp,
            'news_count': len(news),
            'news_items': [
                {
                    'title': item['title'],
                    'source': item['source'],
                    'link': item['link'],
                    'published': item['published'].isoformat()
                }
                for item in news[:10]
            ],
            'analysis': analysis,
            'linkedin_post': post,
            'ai_image_prompts': image_prompts
        }
        
        # Save JSON
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2, ensure_ascii=False)
        
        # Also save post as text file for easy copying
        post_filename = f"linkedin_post_{timestamp}.txt"
        with open(post_filename, 'w', encoding='utf-8') as f:
            f.write("=" * 70 + "\n")
            f.write("LINKEDIN POST\n")
            f.write("=" * 70 + "\n\n")
            f.write(post)
            f.write("\n\n" + "=" * 70 + "\n")
            f.write("AI IMAGE PROMPTS\n")
            f.write("=" * 70 + "\n\n")
            f.write(image_prompts)
        
        print(f"💾 Output saved to: {filename}")
        print(f"📝 LinkedIn post saved to: {post_filename}")
        
        return filename
    
    def run(self, hours: int = 24, style: str = "thought-leader"):
        """Main agent workflow"""
        print("\n" + "="*70)
        print("🤖 CYBERSECURITY NEWS AGENT - LOCAL LLM (Ollama)")
        print("="*70)
        
        # Check Ollama connection
        if not self.check_ollama_connection():
            return None
        
        # Step 1: Fetch news
        news = self.fetch_latest_news(hours=hours)
        
        if not news:
            print("❌ No recent news found.")
            return None
        
        # Display news titles
        print("📰 Top News Items:")
        for i, item in enumerate(news[:5], 1):
            print(f"  {i}. {item['title']}")
        print()
        
        # Step 2: Analyze news
        analysis = self.analyze_news(news)
        
        print("="*70)
        print("📊 ANALYSIS:")
        print("="*70)
        print(analysis)
        print()
        
        # Step 3: Generate LinkedIn post
        post = self.generate_linkedin_post(analysis, style=style)
        
        print("="*70)
        print("📝 GENERATED LINKEDIN POST:")
        print("="*70)
        print(post)
        print("="*70)
        print()
        
        # Step 4: Generate AI image prompts
        image_prompts = self.generate_image_prompt(post, analysis)
        
        print("="*70)
        print("🎨 AI IMAGE GENERATION PROMPTS:")
        print("="*70)
        print(image_prompts)
        print("="*70)
        
        # Step 5: Save results
        output_file = self.save_output(news, analysis, post, image_prompts)
        
        result = {
            'news': news,
            'analysis': analysis,
            'post': post,
            'image_prompts': image_prompts,
            'output_file': output_file
        }
        
        print("\n✅ Agent workflow completed successfully!")
        return result


def list_models():
    """List all available Ollama models"""
    agent = CyberSecurityNewsAgent()
    models = agent.list_available_models()
    
    if models:
        print("\n" + "="*70)
        print("📦 AVAILABLE OLLAMA MODELS")
        print("="*70)
        for model in models:
            name = model.get('name', 'Unknown')
            size = model.get('size', 0) / (1024**3)  # Convert to GB
            modified = model.get('modified_at', 'Unknown')
            print(f"\n  Model: {name}")
            print(f"  Size:  {size:.2f} GB")
            print(f"  Modified: {modified}")
        print("\n" + "="*70)
        print(f"\nTo use a model: python agent.py <style> --model <model_name>")
        print("Example: python agent.py thought-leader --model llama3.1:70b")
        print("="*70)
    else:
        print("❌ No models found or cannot connect to Ollama")


def main():
    """Main entry point"""
    import sys
    
    # Parse command line arguments
    style = "thought-leader"  # default
    model = "gpt-oss:20b"  # default
    
    args = sys.argv[1:]
    
    # Check for --list-models flag
    if "--list-models" in args or "-l" in args:
        list_models()
        return
    
    # Parse style (first positional argument)
    if len(args) > 0 and args[0] in ["short", "thought-leader", "technical", "personal-story"]:
        style = args[0]
        args = args[1:]
    
    # Parse --model flag
    if "--model" in args:
        model_index = args.index("--model")
        if model_index + 1 < len(args):
            model = args[model_index + 1]
    elif "-m" in args:
        model_index = args.index("-m")
        if model_index + 1 < len(args):
            model = args[model_index + 1]
    
    # Create agent with selected model
    agent = CyberSecurityNewsAgent(model=model)
    
    print(f"\n🎯 Configuration:")
    print(f"  Style: {style}")
    print(f"  Model: {model}")
    print()
    
    # Run the agent (fetch news from last 24 hours)
    result = agent.run(hours=24, style=style)
    
    if result:
        print("\n" + "="*70)
        print("Next steps:")
        print("1. Review the generated LinkedIn post above")
        print("2. Use the AI image prompts in DALL-E, Midjourney, or Stable Diffusion")
        print("3. Edit post if needed")
        print("4. Copy and post to LinkedIn with generated image")
        print("\n💡 Usage:")
        print("  Styles: short, thought-leader, technical, personal-story")
        print("  Models: Use --list-models to see available models")
        print(f"\n  Current: {style} with {model}")
        print("="*70)


if __name__ == "__main__":
    main()
