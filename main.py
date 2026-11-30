import os
from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat.chat_completion import ChatCompletion
from openai.types.completion_usage import CompletionUsage


# Load API Key
load_dotenv()
api_key: str | None = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError("No API Key found, make sure the key format is correct")

# Create an OpenAI Client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

response: ChatCompletion = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": prompt,
        }
    ],
)

# AI response to the prompt
prompt_return: str | None = response.choices[0].message.content

# Tokens used for the prompt and the response
usage: CompletionUsage | None = response.usage
if usage is None:
    raise RuntimeError("API Request failed")
prompt_tokens: int = usage.prompt_tokens
response_tokens: int = usage.completion_tokens



def main() -> None:
    print(f"User prompt: {prompt}\n")
    print("TOKENS USED IN THE RESPONSE:")
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {response_tokens}\n")
    print("Response:")
    print(prompt_return)


if __name__ == "__main__":
    main()
