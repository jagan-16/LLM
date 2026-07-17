from google import genai
from google.genai import types 
import os
from dotenv import load_dotenv

load_dotenv()




client  = genai.Client(api_key = os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model = "gemini-3.1-flash-lite" ,
    contents = "Explain what REST APIs are . be short within 100 words" , 
    config= types.GenerateContentConfig(
        temperature= 7,
        max_output_tokens= 200
    )
)

print(response.text)