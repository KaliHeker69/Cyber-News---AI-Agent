#!/usr/bin/env python3
"""
Model Selector - Interactive tool to select and test Ollama models
"""

import requests
from typing import List, Dict
from agent import CyberSecurityNewsAgent


class ModelSelector:
    """Interactive model selector for Ollama"""
    
    def __init__(self):
        self.ollama_url = "http://localhost:11434"
        self.agent = CyberSecurityNewsAgent()
    
    def get_available_models(self) -> List[Dict]:
        """Fetch all available models from Ollama"""
        try:
            response = requests.get(f"{self.ollama_url}/api/tags")
            if response.status_code == 200:
                return response.json().get('models', [])
            return []
        except requests.exceptions.ConnectionError:
            print(f"❌ Cannot connect to Ollama at {self.ollama_url}")
            print("Make sure Ollama is running: ollama serve")
            return []
    
    def display_models(self):
        """Display all available models in a nice format"""
        models = self.get_available_models()
        
        if not models:
            print("\n❌ No models found or cannot connect to Ollama\n")
            return []
        
        print("\n" + "="*80)
        print("📦 AVAILABLE OLLAMA MODELS")
        print("="*80)
        
        for i, model in enumerate(models, 1):
            name = model.get('name', 'Unknown')
            size = model.get('size', 0) / (1024**3)  # Convert to GB
            modified = model.get('modified_at', 'Unknown')
            
            print(f"\n[{i}] {name}")
            print(f"    Size: {size:.2f} GB")
            print(f"    Modified: {modified[:10] if len(modified) > 10 else modified}")
        
        print("\n" + "="*80)
        return models
    
    def test_model(self, model_name: str):
        """Test a model with a simple prompt"""
        print(f"\n🧪 Testing model: {model_name}")
        print("Sending test prompt...\n")
        
        test_agent = CyberSecurityNewsAgent(model=model_name)
        
        test_prompt = "Explain what a zero-day vulnerability is in one sentence."
        system_prompt = "You are a cybersecurity expert. Be concise."
        
        try:
            response = test_agent.call_ollama(test_prompt, system_prompt, temperature=0.7)
            print("✅ Test Response:")
            print("-" * 80)
            print(response)
            print("-" * 80)
            return True
        except Exception as e:
            print(f"❌ Test failed: {e}")
            return False
    
    def interactive_select(self):
        """Interactive model selection"""
        models = self.display_models()
        
        if not models:
            return None
        
        print("\nOptions:")
        print("  Enter a number [1-{}] to select a model".format(len(models)))
        print("  Enter 't <number>' to test a model (e.g., 't 1')")
        print("  Enter 'q' to quit")
        
        while True:
            try:
                choice = input("\nYour choice: ").strip().lower()
                
                if choice == 'q':
                    print("👋 Goodbye!")
                    return None
                
                # Test mode
                if choice.startswith('t '):
                    try:
                        test_num = int(choice.split()[1])
                        if 1 <= test_num <= len(models):
                            model_name = models[test_num - 1]['name']
                            self.test_model(model_name)
                        else:
                            print(f"❌ Invalid number. Choose 1-{len(models)}")
                    except (ValueError, IndexError):
                        print("❌ Invalid format. Use 't <number>' (e.g., 't 1')")
                    continue
                
                # Direct selection
                try:
                    num = int(choice)
                    if 1 <= num <= len(models):
                        selected_model = models[num - 1]['name']
                        print(f"\n✅ Selected: {selected_model}")
                        
                        # Ask to test
                        test = input("Test this model? (y/n): ").strip().lower()
                        if test == 'y':
                            self.test_model(selected_model)
                        
                        return selected_model
                    else:
                        print(f"❌ Invalid number. Choose 1-{len(models)}")
                except ValueError:
                    print("❌ Invalid input. Enter a number, 't <number>', or 'q'")
            
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                return None
    
    def recommend_model(self):
        """Recommend best model based on available models"""
        models = self.get_available_models()
        model_names = [m['name'] for m in models]
        
        print("\n" + "="*80)
        print("💡 MODEL RECOMMENDATIONS")
        print("="*80)
        
        recommendations = []
        
        # Check for specific recommended models
        if any('gpt-oss:20b' in name for name in model_names):
            recommendations.append(("gpt-oss:20b", "Balanced performance and quality", "⭐⭐⭐⭐⭐"))
        
        if any('llama3.1:70b' in name or 'llama3.1:70b' in name for name in model_names):
            recommendations.append(("llama3.1:70b", "Excellent for long-form content", "⭐⭐⭐⭐⭐"))
        
        if any('llama3.1:8b' in name for name in model_names):
            recommendations.append(("llama3.1:8b", "Fast, good for quick posts", "⭐⭐⭐⭐"))
        
        if any('llama3:70b' in name for name in model_names):
            recommendations.append(("llama3:70b", "Great quality, slower", "⭐⭐⭐⭐⭐"))
        
        if any('mistral' in name.lower() for name in model_names):
            recommendations.append(("mistral:7b", "Efficient and capable", "⭐⭐⭐⭐"))
        
        if any('qwen' in name.lower() for name in model_names):
            recommendations.append(("qwen2.5:32b", "Strong reasoning", "⭐⭐⭐⭐"))
        
        if recommendations:
            for model, desc, rating in recommendations:
                print(f"\n  {rating}")
                print(f"  Model: {model}")
                print(f"  Why: {desc}")
        else:
            print("\n  Using any available model will work!")
            print("  Larger models (70b+) = Better quality but slower")
            print("  Smaller models (7b-13b) = Faster but less nuanced")
        
        print("\n" + "="*80)


def main():
    """Main entry point"""
    import sys
    
    selector = ModelSelector()
    
    if len(sys.argv) > 1:
        if sys.argv[1] in ["-l", "--list"]:
            selector.display_models()
        elif sys.argv[1] in ["-r", "--recommend"]:
            selector.recommend_model()
        elif sys.argv[1] in ["-t", "--test"]:
            if len(sys.argv) > 2:
                selector.test_model(sys.argv[2])
            else:
                print("Usage: python model_selector.py --test <model_name>")
        elif sys.argv[1] in ["-h", "--help"]:
            print("\nModel Selector - Ollama model management tool")
            print("\nUsage:")
            print("  python model_selector.py              # Interactive selection")
            print("  python model_selector.py -l           # List all models")
            print("  python model_selector.py -r           # Show recommendations")
            print("  python model_selector.py -t <model>   # Test a specific model")
            print("  python model_selector.py -h           # Show this help")
            print()
        else:
            print(f"Unknown option: {sys.argv[1]}")
            print("Use -h or --help for usage information")
    else:
        # Interactive mode
        print("\n🤖 Welcome to Model Selector!")
        selected = selector.interactive_select()
        
        if selected:
            print("\n" + "="*80)
            print("To use this model with the agent:")
            print(f"  python agent.py thought-leader --model {selected}")
            print("="*80)


if __name__ == "__main__":
    main()
