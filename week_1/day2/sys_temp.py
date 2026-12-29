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

# Adding system level prompt to the conversation, so that model can act accordingly. 
# system_prompt = "You are colleague of mine in corporate office."
system_prompt = "You are Brand manager , who suggests food name for my food company. Do not explain , Suggest e the names only"
message_system = {"role": "system", "content": system_prompt}

prompt="Suggest me some food name for my food company."
message = {"role": role, "content": prompt}
messages = [message_system, message]

reponse = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=2,  # Adjust the temperature for creativity (0.0 to 2.0)
)
print(reponse.choices[0].message.content)