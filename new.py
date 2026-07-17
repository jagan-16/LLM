from llm_client import LLMClient 


llm = LLMClient(provider= "groq")

response = llm.generate("explain jwt in simple word ")

print(response)