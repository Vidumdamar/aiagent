import argparse
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletion

from call_function import available_functions, call_function
from config import MAX_ITERS
from prompts import system_prompt


def generate_content(client: OpenAI, messages:list[dict]) -> ChatCompletion:
    response: ChatCompletion = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    if not response.usage:
        raise RuntimeError("Problem with API")
    return response


def response_printer(args, response: ChatCompletion, messages) -> bool:
    message = response.choices[0].message
    messages.append(message)
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            messages.append(result_message)
            if not result_message["content"]:
                raise Exception("Error: Empty 'content")
            if args.verbose:
                print(f"-> {result_message['content']}")
        return False
    else:
        print("Response:")
        print(message.content)
        return True

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("Enviroment variable wasn't found")
    client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )

    messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": args.user_prompt}
    ]

    for _ in range(MAX_ITERS):
        response = generate_content(client, messages)
        completed_response = response_printer(args, response, messages)
        if completed_response:
            return
    print("Maximum number of iteration was reached")
    sys.exit(1)



if __name__ == "__main__":
    main()
