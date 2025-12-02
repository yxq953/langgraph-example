from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="glm-4.5-air",
    api_key="19eb3acebbed4267bd5980776dfc327f.hqnfZ1tEgJtiKuLW",
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)
response = llm.invoke("Hello, world!")
print(response.content)