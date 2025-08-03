import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys


def main():
    if len(sys.argv) < 2:
        print("Error: No prompt provided.")
        sys.exit(1)
    
    verbose = False
    if sys.argv[-1] == "--verbose":
        verbose = True
        if len(sys.argv) < 3:
            print("Error: No Prompt provided!")
            sys.exit(1)
        prompt = sys.argv[1]
    else:
        prompt = sys.argv[1]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    message = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]

    response = client.models.generate_content(
        model='gemini-2.0-flash-001', contents=message
    )

    if verbose:
        print(f"User prompt: {prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    print(response.text)

if __name__ == "__main__":
    main()
