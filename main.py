import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse


def main():
    #print("Hello from aiagent!")

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key == None:
        raise RuntimeError("No API Key Found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access 'arge.user_prompt'

    messages = [
        {"role": "user", "content": args.user_prompt},
    ]

    response = client.chat.completions.create(
        model="openrouter/free",
        messages = messages,
    )

    if response.usage is None:
        raise RuntimeError("failed API request for prompt")


    prompt_tokens = response.usage.prompt_tokens
    completion_tokens = response.usage.completion_tokens

    user_prompt = args.user_prompt

    if args.verbose is True:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {completion_tokens}")
    

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
