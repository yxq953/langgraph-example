from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# ChatOpenAI 实例（确保你有 OPENAI_API_KEY）
llm = ChatOpenAI(
    model="glm-4.5-air",
    api_key="19eb3acebbed4267bd5980776dfc327f.hqnfZ1tEgJtiKuLW",
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)

# 构建消息列表（Conversation history）
messages = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="What is LangGraph?"),
    AIMessage(content="LangGraph is a workflow engine for LLMs."),
    HumanMessage(content="Explain it like I’m 5.")
]

# 调用 LLM
response = llm.invoke(messages)

print("------------ AI 回复 ------------")
print(response.content)
