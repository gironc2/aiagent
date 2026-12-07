import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
import json
import sys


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
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages = messages,
            tools=available_functions,
        )

        if response.usage is None:
            raise RuntimeError("failed API request for prompt")


        prompt_tokens = response.usage.prompt_tokens
        completion_tokens = response.usage.completion_tokens
        message = response.choices[0].message
        messages.append(message)

        user_prompt = args.user_prompt

        if args.verbose:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {completion_tokens}")
        

        if message.tool_calls:
            for tool_call in message.tool_calls:
                #function_args = json.loads(tool_call.function.arguments or "{}")
                #print(f"Calling funtion: {tool_call.function.name}({function_args})")
                result_message = call_function(tool_call, args.verbose)
                if not result_message["content"]:
                    raise Exception("result_message has no content")

                messages.append(result_message)

                if args.verbose:
                    print(f"-> {result_message['content']}")

        else:
            print(response.choices[0].message.content)
            return

    print("Main ran out of attempts, Final response was not reached")
    sys.exit(1)


if __name__ == "__main__":
    main()
