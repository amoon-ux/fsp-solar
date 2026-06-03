"""
Test script for FSP Chatbot Gemini Integration
Run this to test if the chatbot module is working correctly
"""

import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from chatbot import get_gemini_response
    print("✅ Successfully imported chatbot module")
except ImportError as e:
    print(f"❌ Failed to import chatbot module: {e}")
    sys.exit(1)

# Test messages
test_cases = [
    "Hello!",
    "What solar panels do you have?",
    "Tell me about inverters",
    "How much does a battery cost?",
    "Do you provide installation?",
]

print("\n" + "="*60)
print("FSP CHATBOT - GEMINI AI INTEGRATION TEST")
print("="*60 + "\n")

for i, message in enumerate(test_cases, 1):
    print(f"Test {i}/{len(test_cases)}")
    print(f"User: {message}")
    
    try:
        response = get_gemini_response(message)
        print(f"Bot: {response}")
        print("✅ Success\n")
    except Exception as e:
        print(f"❌ Error: {e}\n")

print("="*60)
print("Testing complete!")
print("="*60)
