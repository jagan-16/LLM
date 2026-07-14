from google import genai
import os
from dotenv import load_dotenv

load_dotenv()




client  = genai.Client(api_key = os.getenv("API_KEY"))

response = client.models.generate_content(
    model = "gemini-2.5-flash" ,
    contents = "tell the top 10 programming language in 1999 . just the name "
)

print(response.text)