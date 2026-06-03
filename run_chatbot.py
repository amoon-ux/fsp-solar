#!/usr/bin/env python3
"""
Simple terminal CLI to interact with the chatbot.

Usage:
    python run_chatbot.py

Notes:
 - Make sure your virtualenv is active and dependencies installed.
 - Set `GEMINI_API_KEY` and `GEMINI_MODEL` in a .env file or environment.
"""
from dotenv import load_dotenv
import os


def main():
    load_dotenv()
    # import chatbot after loading env so its module-level client reads env vars
    from chatbot import get_gemini_response

    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL")
    print("Chatbot CLI — type 'exit' or Ctrl-C to quit.")
    if not api_key or not model:
        print("Warning: GEMINI_API_KEY or GEMINI_MODEL not set; API calls may fail.")

    try:
        while True:
            user = input("You: ").strip()
            if not user:
                continue
            if user.lower() in ("exit", "quit"):
                break
            resp = get_gemini_response(user)
            print("Bot:", resp)
    except KeyboardInterrupt:
        print("\nExiting.")


if __name__ == "__main__":
    main()
