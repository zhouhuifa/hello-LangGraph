from langchain_openai import OpenAIEmbeddings
from agent.env_utils import XIAOAI_API_KEY, XIAOAI_BASE_URL

openai_embedding = OpenAIEmbeddings(
    api_key=XIAOAI_API_KEY,
    base_url=XIAOAI_BASE_URL,
    model='text-embedding-3-large',
    dimensions=512,
)

resp = openai_embedding.embed_documents(
    ['我喜欢人工智能', '今天天气很不错']
)

print(resp[0])
print(len(resp[0]))

print(resp[1])
print(len(resp[1]))