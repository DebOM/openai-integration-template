import openai
import pandas as pd
from utils.getKey import get_openai_api_key



# API key here retrieved from macOS Keychain
openai_api_key = get_openai_api_key()


# chat completion method
# https://platform.openai.com/docs/guides/text-generation/chat-completions-api
client = openai.OpenAI(
    # This is the default and can be omitted
    api_key=openai_api_key
)

def get_completion(prompt, model="gpt-4.1"):
    messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0
    )
    return response.choices[0].message.content.strip()

prompt = f"""

What is the price of MSFT stock today? Please provide the current price in USD.

"""

response = get_completion(prompt)
print(response)
#If this runs successfully, your API key is working!

