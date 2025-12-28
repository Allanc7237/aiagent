import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    # loads the api_key
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("no api key found")
    # makes client and generates a response from the chatbot
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user",parts=[types.Part(text=args.user_prompt)])]
    x=0
    while x < 20 :
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt),
                )
            if not response.usage_metadata:
                raise RuntimeError("Usage_meta_data not found")
            if args.verbose:
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            for item in response.candidates:
                messages.append(item.content)
            if not response.function_calls  and response.text:
                print(f"Final response:")
                print(response.text)
                break 

            
            function_call = response.function_calls
            function_results = []
                    
                
            for item in function_call:
                function_call_result = call_function(item, verbose=args.verbose)
                if not function_call_result.parts:
                    raise Exception("empty parts list")
                if function_call_result.parts[0].function_response is None:
                    raise Exception("Nothing in response")
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("Nothing in response.response")
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

            function_prompt = types.Content(role="user",parts=function_results)
            messages.append(function_prompt)
            x+=1
        except Exception as e:
            print (f"Error: error found at: {e}")


if __name__ == "__main__":
    main()


