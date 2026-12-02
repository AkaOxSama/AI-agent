import os
import argparse
import json

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions





def main() -> None:
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # Load API Key
    load_dotenv()
    api_key: str | None = os.environ.get("OPENROUTER_API_KEY")

    if api_key is None:
        raise RuntimeError("No API Key found, make sure the key format is correct")

    
    user_prompt = args.user_prompt
    is_verbose = args.verbose

    # Create an OpenAI Client
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions, # type: ignore
    )

    generate_content(client, messages, is_verbose, user_prompt)


# Helper function to handle generated responses
def generate_content(client: OpenAI, messages: list, is_verbose: bool, user_prompt: str) -> None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )

    message = response.choices[0].message

    if message.tool_calls:
        for tool_call in message.tool_calls:
            if tool_call.type != "function":
                continue
            function_args = json.loads(tool_call.function.arguments or "{}")
            print(f"Calling function: {tool_call.function.name}({function_args})")
    else:
        if message.content is None:
            raise RuntimeError("API Request failed")

        usage = response.usage
        if usage is None:
            raise RuntimeError("API Request failed")
        prompt_tokens = usage.prompt_tokens
        response_tokens = usage.completion_tokens

        if is_verbose:
            verbose_print(user_prompt, message.content, prompt_tokens, response_tokens)
        else:
            base_print(message.content)

# Helper function to print base response
def base_print(prompt_return: str) -> None:
    print(f"Response:")
    print(f"{prompt_return}")

# Helper function to print more metadata with the response
def verbose_print(user_prompt: str, prompt_return: str, prompt_tokens: int, response_tokens: int) -> None:
    print(f"User prompt: {user_prompt}\n")
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {response_tokens}\n")
    print(f"Response:")
    print(f"{prompt_return}")


if __name__ == "__main__":
    main()
