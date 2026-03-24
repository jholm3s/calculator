import os
import argparse
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import call_function, available_functions


load_dotenv()

def main():
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for i in range(20):
        response = client.models.generate_content(
                model='gemini-2.5-flash', 
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt
                    ),
                )

        # append candidate content to messages
        for candidate in response.candidates:
            messages.append(candidate.content)
        
        # if no function calls, we're done
        if not response.function_calls:
            print(response.text)
            break
        
        # collect tool results
        function_responses = []
        for function_call in response.function_calls:
            result = call_function(function_call, verbose=args.verbose)
            function_responses.append(result.parts[0])
        
        # append tool results to messages
        messages.append(types.Content(role="user", parts=function_responses))
    else:
        print("Max iterations reached")
        sys.exit(1)
            


if __name__ == "__main__":
    main()
