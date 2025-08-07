#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenAI Chat Script
A simple script to interact with OpenAI's GPT models
"""

import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

class OpenAIChat:
    def __init__(self, api_key=None, model="gpt-4o-mini"):
        """
        Initialize OpenAI client
        
        Args:
            api_key (str): OpenAI API key. If None, will try to get from environment
            model (str): Model to use (gpt-4o-mini is the cheapest GPT-4 model)
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable or pass it directly.")
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = model
        
        print(f"🤖 Connected to OpenAI with model: {self.model}")
    
    def ask_question(self, question, system_message=None, max_tokens=1000):
        """
        Ask a question to the AI model
        
        Args:
            question (str): The question to ask
            system_message (str): Optional system message to set context
            max_tokens (int): Maximum tokens in response
            
        Returns:
            str: AI response
        """
        try:
            messages = []
            
            # Add system message if provided
            if system_message:
                messages.append({"role": "system", "content": str(system_message)})
            
            # Add user question
            messages.append({"role": "user", "content": str(question)})
            
            print(f"📤 Sending question: {question}")
            
            # Make API call
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=max_tokens,
                temperature=0.7
            )
            
            answer = response.choices[0].message.content
            print(f"📥 Response received!")
            
            return str(answer) if answer else "No response received"
            
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def interactive_chat(self):
        """
        Start an interactive chat session
        """
        print("💬 Starting interactive chat")
        print("Type 'exit' or 'quit' to end")
        print("-" * 50)
        
        while True:
            try:
                question = input("\n🤔 Your question: ").strip()
                
                if question.lower() in ['exit', 'quit']:
                    print("👋 Goodbye!")
                    break
                
                if not question:
                    print("Please enter a question")
                    continue
                
                answer = self.ask_question(question)
                print(f"\n🤖 Answer:\n{answer}")
                print("-" * 50)
                
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

def main():
    """
    Main function - example usage
    """
    try:
        # Create chat instance (API key will be read from environment)
        chat = OpenAIChat(model="gpt-4o-mini")
        
        # Start interactive chat
        chat.interactive_chat()
        
    except Exception as e:
        print(f"❌ Script error: {e}")
        print("💡 Make sure to set your OPENAI_API_KEY in a .env file or environment variable")

if __name__ == "__main__":
    main() 