from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from langchain_core.tools import tool

# -------------------------------
# 1. 定义工具
# -------------------------------
@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b

# -------------------------------
# 2. 初始化 LLM + 绑定工具
# -------------------------------
llm = ChatOpenAI(
    model="glm-4.5-air",
    api_key="19eb3acebbed4267bd5980776dfc327f.hqnfZ1tEgJtiKuLW",
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)
llm_with_tools = llm.bind_tools([multiply])

# -------------------------------
# 3. 第一次 LLM 调用
# -------------------------------
messages = [
    HumanMessage(content="请帮我计算 12 × 8"),
]

response = llm_with_tools.invoke(messages)

print("\n==== 第一次返回（模型决定是否要调用工具） ====")
print(response.content)

# -------------------------------
# 4. 执行工具调用
# -------------------------------
if response.tool_calls:
    tool_results_messages = []

    for tool_call in response.tool_calls:
        name = tool_call["name"]
        args = tool_call["args"]

        print("\n调用工具:", name, args)

        if name == "multiply":
            result = multiply.run(args)

            tool_msg = ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"]
            )
            tool_results_messages.append(tool_msg)

    # -------------------------------
    # 5. 第二次调用模型：必须包含「原始消息 + 工具调用消息 + 工具结果」
    # -------------------------------
    final_messages = messages + [response] + tool_results_messages

    final_answer = llm_with_tools.invoke(final_messages)

    print("\n==== 最终答案 ====")
    print(final_answer.content)
