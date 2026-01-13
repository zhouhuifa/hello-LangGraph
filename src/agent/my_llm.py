from langchain_openai import ChatOpenAI

llm_gpt = ChatOpenAI(
    model='gpt-4o-mini',
    temperature=0.8,
    api_key="sk-6qdmR53tvopwXwSh8usfQVbqJuFGVmLERbAvRPoLNmUwUJSK",
    base_url="https://xiaoai.plus/v1",
)