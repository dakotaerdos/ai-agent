import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from args import args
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
    
env_content = """# -- AI Model --
GEMINI_API_KEY= #Replace with own Gemini API Key"""

def main():
    abs_program_path = os.path.abspath(__file__)
    abs_project_dir = os.path.dirname(abs_program_path)
    abs_env_file_path = os.path.normpath(os.path.join(abs_project_dir, ".env"))

    if not os.path.exists(abs_env_file_path):
        with open(abs_env_file_path, "w") as env_file:
            if env_file.writable:
                chars_written = env_file.write(env_content)
            if chars_written > 0:
                print(f"Generated '.env' file at {abs_env_file_path}.\nPlease update file before continuing.")
                exit(0)
            else:
                print("ERROR: '.env' file was not created correctly.")
                exit(2)

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Error: the api key was not loaded")
    
    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", 
                              parts=[types.Part(text=args.user_prompt)])]

    provided_final_response = False
    for _ in range(args.limit):
        generated_content = generate_content(client, messages)

        if generated_content.candidates:
            for candidate in generated_content.candidates:
                if candidate.content is None:
                    continue
                messages.append(candidate.content)
        
        if generated_content.usage_metadata is None:
            raise RuntimeError("Error: returned content metadata is empty")
        
        function_responses = []
        if generated_content.function_calls is not None:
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
                
                function_responses.append(function_call_response.parts[0])
                if args.verbose:
                    print(f"-> {function_call_response.parts[0].function_response.response}")
        else:
            print(generated_content.text)
            provided_final_response = True
            break

        messages.append(types.Content(role="user",
                                      parts=function_responses))
    
    if not provided_final_response:
        print(f"""Error: Agent exceeded the set limit of cycles.
            Number of cycles: {args.limit}
            You many set a higher limit with '--limit'
            Process Terminated.""")
        exit(1)
    
    exit(0)

if __name__ == "__main__":
    main()
