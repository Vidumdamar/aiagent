import os
from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletion
import argparse
from prompts import system_prompt
from call_function import available_functions
import json

def generate_content(client: OpenAI, messages:list[dict]) -> ChatCompletion:
    response: ChatCompletion = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    if not response.usage:
        raise RuntimeError("Problem with API")
    return response

def response_printer(args, response: ChatCompletion) -> None:
    message = response.choices[0].message
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    if message.tool_calls:
        for tool_call in message.tool_calls:
            function_args = json.loads(tool_call.function.arguments or "{}")
            print(f"Calling function: {tool_call.function.name}({function_args})")
    else:
        print("Response:")
        print(message.content)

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

    response = generate_content(client, messages)

    response_printer(args, response)

if __name__ == "__main__":
    main()
