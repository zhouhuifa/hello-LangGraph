from openai import OpenAI

from agent.env_utils import XIAOAI_API_KEY, XIAOAI_BASE_URL


# 不通过langchain使用embedding

client = OpenAI(
    api_key=XIAOAI_API_KEY,
    base_url=XIAOAI_BASE_URL
)

text ="我喜欢人工智能"
resp = client.embeddings.create(
    model='text-embedding-3-large',
    dimensions=512,
    input=text
)

print(resp.data[0].embedding)
print(len(resp.data[0].embedding))