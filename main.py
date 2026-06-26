import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_function import available_functions, call_function


def generate_content(client, messages):
    model = "gemini-2.5-flash"

    return client.models.generate_content(model=model, 
                                          contents=messages,
                                          config=types.GenerateContentConfig(tools=[available_functions], 
                                                                             system_instruction=system_prompt))

def print_verbose_output(args, generated_content):
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {generated_content.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {generated_content.usage_metadata.candidates_token_count}")
    

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Error: the api key was not loaded")
    
    parser = argparse.ArgumentParser(description="Gemini AI Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", 
                              parts=[types.Part(text=args.user_prompt)])]
    
    generated_content = generate_content(client, messages)
    
    if generated_content.usage_metadata is None:
        raise RuntimeError("Error: returned content metadata is empty")
    
    if generated_content.function_calls is not None:
         function_results = []
         for call in generated_content.function_calls:
            if args.verbose:
                function_call_response = call_function(call, True)
            else:    
                function_call_response = call_function(call, False)

            if not function_call_response.parts:
                raise Exception("Error: function parts list is empty")
            if function_call_response.parts[0].function_response is None:
                raise Exception("Error: function response object is empty")
            if function_call_response.parts[0].function_response.response is None:
                raise Exception("Error: function response is empty")
            
            function_results.append(function_call_response.parts[0])
            if args.verbose:
                print(f"-> {function_call_response.parts[0].function_response.response}")

    else:
        print(generated_content.text)

if __name__ == "__main__":
    main()
