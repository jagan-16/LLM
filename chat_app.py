from google import genai
import os 
import json 
from pydantic import BaseModel
from dotenv import load_dotenv



class responseStructure(BaseModel):
    title: str
    summary:str
    tags:list[str]

load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API_KEY not found in .env")

client = genai.Client(api_key= api_key)

conversation = []

print("Welcome to chat app")
print ("to exit type exit ")

while True :
    
    user_input = input ("you : ")
    
    if user_input.lower() == "exit" :
        print("Goodbye !")
        break
    
    conversation.append(
        {
            "role": "user",
            "parts" : [
                {
                    "text":user_input
                }
            ] 
            
        }
    )
    try : 
        stream  = client.models.generate_content_stream(
            model= "gemini-3-flash-preview",
            config ={
                "system_instruction":"""
                You are a technical interviewer.
                Answer briefly and highlight only the information a candidate should know during an interview.
                """ ,
                "response_schema" :responseStructure ,
                "response_mime_type":"application/json"
                } ,
            contents=conversation
            
        )
        
        json_response = ""

        print("Streaming JSON:\n")

        for chunk in stream:

            if chunk.text:
                print(chunk.text, end="", flush=True)
                json_response += chunk.text

        print("\n")
        print(json_response)

        # Convert JSON string into Python dictionary
        data = json.loads(json_response)

        # Validate using Pydantic
        article = responseStructure(**data)

       
       
        conversation.append(
            {
                "role" : "model" ,
                "parts" : [
                    {
                        "text" : json_response
                    }
                ]
            }
        )
        
    except Exception as e :
        conversation.pop()
        print(f"\nError :{e}\n ")
        continue
