from langchain_core.messages import AnyMessage
from langchain_core.runnables import RunnableConfig
from langgraph.prebuilt import create_react_agent
from langgraph.prebuilt.chat_agent_executor import AgentState

from agent.my_llm import llm_gpt
from agent.tools.tool_demo3 import calculate3
from agent.tools.tool_demo4 import runnable_tool
from agent.tools.tool_demo5 import MySearchTool

# 创建网络搜索的工具
mySearchtool = MySearchTool()

def prompt(state: AgentState, config: RunnableConfig) -> list[AnyMessage] :
    user_name = config['configurable'].get('user_name', 'zs')
    print(user_name)
    system_message = f'你是一个智能助手，尽可能的调用工具回答用户的问题，当前用户的名字是：{user_name}'
    return [{'role': 'system', 'content': system_message}] + state['messages']


graph = create_react_agent(
    llm_gpt,
    tools=[calculate3, runnable_tool, mySearchtool],
    prompt=prompt
)