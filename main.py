import os
import argparse

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat.chat_completion import ChatCompletion
from openai.types.completion_usage import CompletionUsage


# Load API Key
load_dotenv()
api_key: str | None = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError("No API Key found, make sure the key format is correct")



def main() -> None:
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()

    user_prompt = args.user_prompt

    # Create an OpenAI Client
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )


    response: ChatCompletion = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "user",
                "content": user_prompt,
            }
        ],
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

    print(f"User prompt: {user_prompt}\n")
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {response_tokens}\n")
    print(f"Response:")
    print(f"{prompt_return}")


if __name__ == "__main__":
    main()
