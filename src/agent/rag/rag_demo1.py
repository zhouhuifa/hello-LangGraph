from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains.history_aware_retriever import create_history_aware_retriever
from langchain_classic.chains.retrieval import create_retrieval_chain
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory

from agent.embedding及数据库.Chroma案例1 import vector_store
from agent.my_llm import llm_gpt

# 构建向量数据库


# 系统提示词： 用于将带有聊天历史的问题转化为独立问题

contextualize_q_system_prompt = (
    "给定聊天历史和最新的用户问题（可能引用聊天历史中的上下文），"
    "将其重新表述为一个独立的问题（不需要聊天历史也能理解）"
    "不要回答问题，只需在需要时重新表述问题，否则保持原样。"
)
# 创建聊天提示模版
contextualize_q_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", contextualize_q_system_prompt), # 系统用户提示词
        MessagesPlaceholder("chat_history"), # 聊天历史占位符
        ("human", "{input}") # 用户输入占位符
    ]
)

# 创建一个向量数据库的检索器
retriever = vector_store.as_retriever(search_kwargs={'k': 2})

# 创建一个上下文感知的检索器
history_aware_retriever = create_history_aware_retriever(
    llm_gpt, retriever, contextualize_q_prompt
)

# RAG的代码
# 系统提示词： 定义助手的行为和回答规范
system_prompt = (
    "你是一个淘宝客服助手。"
    "使用以下检索到的上下文来回答问题。"
    "如果不知道答案，就说“正在为您呼叫人工客服”"
    "回答最多三句话，保持简洁。"
    "\n\n"
    "{context}" # 从向量数据库中检索出来的doc
)

# 创建问答提示模版
qa_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
    ]
)

# 创建文档处理链
question_chain = create_stuff_documents_chain(llm_gpt, qa_prompt)

# 创建RAG检索链
rag_chain = create_retrieval_chain(history_aware_retriever, question_chain)

store = {}
def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

conversational_rag_chain = RunnableWithMessageHistory(
    rag_chain,
    get_session_history,
    input_messages_key='input',
    history_messages_key='chat_history',
    output_messages_key='answer', # 输出消息的键
)

# resp1 = conversational_rag_chain.invoke(
#     {"input" : "可以开票吗"},
#     config={
#         "configurable": {"session_id": "user123"}
#     }
# )
# print("问题：可以开票吗")
# print("回答：" + resp1['answer'], end='\n\n')
#
#
#
# resp1 = conversational_rag_chain.invoke(
#     {"input" : "税前还是税后"},
#     config={
#         "configurable": {"session_id": "user123"}
#     }
# )
# print("问题：税前还是税后")
# print("回答：" + resp1['answer'])