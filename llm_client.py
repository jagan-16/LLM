import os 
import logging
import time
from groq import Groq
from dotenv import load_dotenv


logging.basicConfig(
    level=logging.INFO,
    format= "%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)
class llmClient :
    
    
    def __init__(self , provider : str):
             
        self.provider = provider.lower  
        load_dotenv()
        
        if self.provider == "groq":
            
            logger.info("loading GROQ api")
            
            
            api_key = os.getenv("GROQ_API_KEY")
            
            logger.info("GROQ api loaded")
            
            if not api_key:
                logger.error("GROQ_API_KEY not found")
                raise ValueError("GROQ_API_KEY not found")
            
            logger.info("Creating GROQ client")
            
            self.client = Groq(api_key= api_key , timeout= 30 )
            
            logger.info("GROQ client created successfully")
            
        elif self.provider == "gemini":
            logger.info("loading GROQ api")
            
            
            api_key = os.getenv("GROQ_API_KEY")
            
            logger.info("GROQ api loaded")
            
            if not api_key:
                logger.error("GROQ_API_KEY not found")
                raise ValueError("GROQ_API_KEY not found")
            
            logger.info("Creating GROQ client")
            
            self.client = Groq(api_key= api_key , timeout= 30 )
            
            logger.info("GROQ client created successfully")
            
        else :
            raise ValueError (f"Unsupported provider {provider}")     
         
    def generate(self , prompt : str) -> str :
            
        max_tries = 3
              
            
        for i in range(1, max_tries + 1) : 
            
            
            try:
                
               logger.info (f"attempt {i} api calling {self.provider}")
               if self.provider == "groq" :
                   return groq_gen(prompt) 
               elif self.provider == "gemini":
                   return gemini_gen(prompt)
                
            except:    
                logger.warning(
                    f"attempt {i} failed"
                )
                if i == max_tries:
                    
                    logger.exception("all tries failed")
                    raise 
                
                logger.info("retry in 2 seconds....")
                time.sleep(2)
            
