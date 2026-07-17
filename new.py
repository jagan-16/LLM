from llm_client import llmClient 


llm = llmClient(provider= "groq")

response = llm.generate("explain jwt in simple word ")

print(response)