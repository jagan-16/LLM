import os 
import logging
import time
from groq import Groq
from google import genai
from google.genai import types
from dotenv import load_dotenv


logging.basicConfig(
    level=logging.INFO,
    format= "%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

load_dotenv()
class LLMClient :
    
    
    def __init__(self , provider : str , timeout : int  = 30 , max_tries : int = 3):
             
        self.provider = provider.lower() 
        self.timeout = timeout 
        self.max_tries = max_tries
        
        
        if self.provider == "groq":
            
            logger.info("loading GROQ api")
            
            
            api_key = os.getenv("GROQ_API_KEY")
            
            logger.info("GROQ api loaded")
            
            if not api_key:
                logger.error("GROQ_API_KEY not found")
                raise ValueError("GROQ_API_KEY not found")
            
            logger.info("Creating GROQ client")
            
            self.client = Groq(api_key= api_key , timeout= self.timeout )
            
            logger.info("GROQ client created successfully")
            
        elif self.provider == "gemini":
            logger.info("loading gemini api")
            
            
            api_key = os.getenv("GEMINI_API_KEY")
            
            logger.info("Gemini api loaded")
            
            if not api_key:
                logger.error("GEMINI_API_KEY not found")
                raise ValueError("GEMINI_API_KEY not found")
            
            logger.info("Creating Gemini client")
            
            self.client = genai.Client(api_key= api_key , 
                                       http_options=types.HttpOptions(
                                           timeout= self.timeout * 1000
                                       ))
            
            logger.info("Gemini client created successfully")
            
        else :
            raise ValueError (f"Unsupported provider {self.provider}")     
         
    def generate(self , prompt : str) -> str :
            
       
              
            
        for i in range(1, self.max_tries + 1) : 
            
            
            try:
                
               logger.info (f"attempt {i} api calling {self.provider}")
               if self.provider == "groq" :
                   return self.groq_gen(prompt) 
               elif self.provider == "gemini":
                   return self.gemini_gen(prompt)
                
            except Exception as e:    
                logger.warning(
                    f"attempt {i} failed {e}"
                )
                if i == self.max_tries:
                    
                    logger.exception("all tries failed")
                    raise 
                
                logger.info("retry in {2**i} seconds....")
                time.sleep(2**i)
            
    def groq_gen(self , prompt: str ):
        
        logger.info("GROQ model is calling")
        
        response = self.client.chat.completions.create(
            model = "llama-3.1-8b-instant" ,
            messages= [
                {
                    "role" : "user" ,
                    "content" : prompt
                }
            ]
        )
        
        logger.info ("Response received successfully!")
        
        return response.choices[0].message.content
        
        
    def gemini_gen(self , prompt : str):
        
        response = self.client.models.generate_content(
                model = "gemini-3.1-flash-lite" ,
                contents = prompt   
                
)

        return response.text