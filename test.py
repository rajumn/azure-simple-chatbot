from openai import AzureOpenAI
import os
from dotenv import load_dotenv
load_dotenv()

print(os.getenv("AZURE_OPENAI_API_KEY"))
print(os.getenv("AZURE_OPENAI_API_VERSION"))
print(os.getenv("AZURE_OPENAI_ENDPOINT"))
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

response = client.chat.completions.create(
    model=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"), #"gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are an AI tutor."},
        {"role": "user", "content": "Explain RAG."}
    ]
)

print(response.choices[0].message.content)