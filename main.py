import os
import argparse

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat.chat_completion import ChatCompletion
from openai.types.completion_usage import CompletionUsage
from prompts import system_prompt


# Load API Key
load_dotenv()
api_key: str | None = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError("No API Key found, make sure the key format is correct")



def main() -> None:
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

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

    response: ChatCompletion = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,  # type: ignore
    )

    # AI response to the prompt
    prompt_return: str | None = response.choices[0].message.content
    if prompt_return is None:
        raise RuntimeError("API Request failed")

    # Tokens used for the prompt and the response
    usage: CompletionUsage | None = response.usage
    if usage is None:
        raise RuntimeError("API Request failed")
    prompt_tokens: int = usage.prompt_tokens
    response_tokens: int = usage.completion_tokens


    if is_verbose:
        verbose_print(user_prompt, prompt_return, prompt_tokens, response_tokens)
    else:
        base_print(prompt_return)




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
