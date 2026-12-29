import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

model ="openai/gpt-oss-120b"



from pydantic import BaseModel
class Ticket(BaseModel):
    name: str
    product: str
    location: str
    email: str
    contact_no: str
    bike: str ## random string add test

schema=Ticket.model_json_schema()
print(schema)

response_format={
    "type": "json_object",
}

#system prompt - to make agent like this 
system_prompt=f"You are a data extraction assistant. Please extract the following information from the customer ticket and provide it in the specified JSON format strictly: {schema}"
message_system = {"role": "system", "content": system_prompt}

# user input - customer ticket
text="Hello My name is Faiz Ahmed. I have an iphone which is not working. My address delhi. My email is faiz@yahoogmail.com , My contact no is 987637 . I broke my passion pro bike too "

# ask from the llm by the user/coder
prompt=f"This is customer ticker . Please extract the following information from the {text}"
message = {"role": "user", "content": prompt}


messages = [message_system,message]

reponse = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format=response_format,
    temperature=2.0,  # Adjust the temperature for creativity (0.0 to 1.0)
)
print(reponse.choices[0].message.content)

# (day4) mahmed@Faiz-Mac day4 % python json_pydantic.py
# {'properties': {'name': {'title': 'Name', 'type': 'string'}, 'product': {'title': 'Product', 'type': 'string'}, 'location': {'title': 'Location', 'type': 'string'}, 'email': {'title': 'Email', 'type': 'string'}, 'contact_no': {'title': 'Contact No', 'type': 'string'}, 'bike': {'title': 'Bike', 'type': 'string'}}, 'required': ['name', 'product', 'location', 'email', 'contact_no', 'bike'], 'title': 'Ticket', 'type': 'object'}
# {"name":"Faiz Ahmed","product":"iphone","location":"delhi","email":"faiz@yahoogmail.com","contact_no":"987637","bike":"passion pro"}
# (day4) mahmed@Faiz-Mac day4 %