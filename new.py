from llm_client import llmClient 


llm = llmClient()

response = llm.generate("explain jwt in simple word ")

print(response)