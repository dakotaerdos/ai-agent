import os
import argparse

from dotenv import load_dotenv
from google import genai

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Error: the api key was not loaded")
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
    
    client = genai.Client(api_key=api_key)
    generated_content = client.models.generate_content(model="gemini-2.5-flash", 
                                                       contents=args.user_prompt)
    
    if generated_content.usage_metadata is None:
        raise RuntimeError("Error: returned content metadata is empty")
    
    print(f"Prompt tokens: {generated_content.usage_metadata.prompt_token_count}\n" +
          f"Response tokens: {generated_content.usage_metadata.candidates_token_count}")
    
    print(generated_content.text)

if __name__ == "__main__":
    main()
