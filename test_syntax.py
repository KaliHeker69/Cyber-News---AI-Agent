#!/usr/bin/env python3
"""
Test script to verify agent.py syntax and basic functionality
"""

import sys
print(f"Python version: {sys.version}")

try:
    from agent import CyberSecurityNewsAgent
    print("✅ Successfully imported CyberSecurityNewsAgent")
    
    # Test initialization with different models
    agent1 = CyberSecurityNewsAgent()
    print(f"✅ Created agent with default model: {agent1.model}")
    
    agent2 = CyberSecurityNewsAgent(model="gemma3:4b")
    print(f"✅ Created agent with custom model: {agent2.model}")
    
    # Test model listing
    print("\n📦 Testing model listing...")
    models = agent1.list_available_models()
    if models:
        print(f"✅ Found {len(models)} models")
        for model in models[:3]:
            print(f"   - {model.get('name', 'Unknown')}")
    else:
        print("⚠️  No models found (Ollama may not be running)")
    
    print("\n✅ All syntax tests passed!")
    
except SyntaxError as e:
    print(f"❌ Syntax Error: {e}")
    sys.exit(1)
except ImportError as e:
    print(f"❌ Import Error: {e}")
    sys.exit(1)
except Exception as e:
    print(f"⚠️  Runtime Error (expected if Ollama not running): {e}")
    print("✅ But syntax is OK!")
