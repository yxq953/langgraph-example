# LangGraph 基础概念示例

本项目包含 LangGraph 的基础概念和示例代码，帮助你理解和使用 LangGraph 构建工作流。

## 项目结构

### 01 LangGraph基础概念
- **1.0 Introduction** - 基础介绍和入门示例

## 1.0 Introduction 文件说明

| 文件名 | 功能描述 | 主要内容 |
|--------|----------|----------|
| `basic_llm_chat.py` | 基础 LLM 聊天 | 使用 ChatOpenAI 连接 GLM 模型的简单聊天示例 |
| `langgraph_conditional_routing.py` | 条件路由 | LangGraph 条件路由和节点执行流程演示 |
| `conversation_messages.py` | 消息管理 | 处理对话历史和结构化消息列表 |
| `tool_integration_example.py` | 工具集成 | 定义工具、绑定和执行工具调用的完整流程 |

## 快速开始

1. 安装依赖：
```bash
pip install langgraph langchain-openai
```

2. 运行示例：
```bash
# 进入示例目录
cd "01 LangGraph基础概念/1.0 Introduction"

# 运行基础聊天示例
python basic_llm_chat.py

# 运行条件路由示例
python langgraph_conditional_routing.py
```

## 依赖项

- `langgraph` - LangGraph 核心库
- `langchain-openai` - OpenAI 兼容的 Chat API 客户端
- `langchain-core` - LangChain 核心功能

## 配置说明

示例中使用的是智谱 AI 的 GLM 模型，你需要：

1. 获取智谱 AI 的 API Key
2. 在代码中配置正确的 API Key 和 base_url

## 许可证

本项目仅供学习和研究使用。
