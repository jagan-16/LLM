from google import genai
import os 
from dotenv import load_dotenv


load_dotenv()
api_key=os.getenv("API_KEY")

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
            model= "gemini-2.5-flash",
            config ={
                "system_instruction":"""You are a technical interviewer.
    Answer briefly and highlight only the information a candidate should know during an interview."""} ,
            contents=conversation
        )
        
        ai_res = ""
        print("\nGemini: ", end="")

        for chunk in stream:
            if chunk.text:
                print(chunk.text, end="" , flush = True )
                ai_res += chunk.text
            
        print()
        
        conversation.append(
            {
                "role" : "model" ,
                "parts" : [
                    {
                        "text" : ai_res
                    }
                ]
            }
        )
        
    except Exception as e :
        conversation.pop()
        print(f"\nError :{e}\n ")
        continue
