import os
import argparse
import json
import sys

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function
from config import MAX_ITER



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

    # Call the response handler in a loop so the agent can iterate different options
    for _ in range(MAX_ITER):
        is_finished: bool | None = generate_content(client, messages, is_verbose)
        if is_finished:
            return

    # Handling a missing final response to the user
    print("Final response to the user has not been found.\nRun out of iterations or missing required function to proceed.")
    sys.exit(1)
        


# Helper function to handle generated responses
def generate_content(client: OpenAI, messages: list, is_verbose: bool) -> bool | None:
    print()
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    usage = response.usage

    if usage is None:
        raise RuntimeError("API request failed")
    
    prompt_tokens = usage.prompt_tokens
    response_tokens = usage.completion_tokens

    if is_verbose:
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}\n")

    message = response.choices[0].message
    messages.append(message)

    if not message.tool_calls:
        print("Response:")
        print(message.content)
        return True

    for tool_call in message.tool_calls:
        if tool_call.type != "function":
            continue
        result_message = call_function(tool_call, is_verbose)
        messages.append(result_message)
        
        if not result_message.get("content"):
            raise RuntimeError("Content not generated, invalid result of call_function")
        
        if is_verbose:
            print(f"-> {result_message['content']}")


        




if __name__ == "__main__":
    main()
