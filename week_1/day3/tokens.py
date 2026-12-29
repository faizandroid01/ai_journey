import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)
model ="openai/gpt-oss-120b"

role="user"
prompt1="Hi"
prompt2="Explain time travel in detail"
prompt3="Write a 1000 words essay on the impact of climate change on global agriculture."
prompts = [prompt1, prompt2, prompt3]

for prompt in prompts:
    message = {"role": role, "content": prompt}
    response = client.chat.completions.create(
    model=model,
    messages=[message],max_tokens=1000,
    temperature=0.7 
    )
    print(response.choices[0].message.content)
    print(f"Prompt: {prompt} -->  prompt tokens: {response.usage.prompt_tokens} , system tokens: {response.usage.completion_tokens} , completion tokens: {response.usage.total_tokens}, Finish reason: {response.choices[0].finish_reason}")


