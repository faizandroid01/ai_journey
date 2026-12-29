AI 8 Weeks 

- tuts from - https://www.youtube.com/watch?v=Vl2WcqdizZ0&list=PLW4OpyGE0RdY&index=3

## Essesntial Details

# Parameter :
	* AI Model : Groq logged in with stepaheadwithvision@gmail.com 
  	  API Key : in secrets
      url = https://console.groq.com/home

	* Vector DB : 
      Qdrant : https://cloud.qdrant.io/accounts/946dd1c2-f65a-475a-ba19-e691a056bb2a/clusters  
      loggedin with : stepaheadwithvision@gmail.com 
      clustername : faiz-ai_journey
      api_key : in_secrets
      cluster endpoint : in_secrets



# Requried :
	* Python - Python 3.9.6
	* VS Code - 
	* Guithb Account - faizandroid01
	* Git -
	* Quadrant website - rag  - 
	* Grok Cloud register - API Key
	* Uv package in python


## Practises for the project 
	* Create folders :  (For every new venv)
		mahmed@Faiz-Mac week_1 % uv init day1
		Initialized project `day1` at `/Users/mahmed/projects/ai/padhowithpratyush/ai_journey/week_1/day1`
	* Create venv :  (For every new venv)
		mahmed@Faiz-Mac day1 % uv venv --python 3.11                
		Using CPython 3.11.15
		Creating virtual environment at: .venv
		Activate with: source .venv/bin/activate
		mahmed@Faiz-Mac day1 % pwd
		/Users/mahmed/projects/ai/padhowithpratyush/ai_journey/week_1/day1
		mahmed@Faiz-Mac day1 % source .venv/bin/activate
		(day1) mahmed@Faiz-Mac day1 % 
	* add groq dot env module 
		(day1) mahmed@Faiz-Mac day1 % uv add  groq python-dotenv    (For every new venv)
		Resolved 16 packages in 447ms
		Prepared 11 packages in 179ms
		Installed 15 packages in 17ms
		 + annotated-types==0.9.0
		 + anyio==4.16.0
		 + certifi==2026.11.20
		 + distro==1.9.0
		 + groq==1.7.0
		 + h11==0.16.0
		 + httpcore==1.0.9
		 + httpx==0.29.0
		 + idna==3.22
		 + pydantic==2.14.4
		 + pydantic-core==2.50.5
		 + python-dotenv==1.2.5
		 + sniffio==1.3.1
		 + typing-extensions==4.16.0
		 + typing-inspection==0.4.5
		(day1) mahmed@Faiz-Mac day1 % 
	* Copy .env to day1 folder 
	*