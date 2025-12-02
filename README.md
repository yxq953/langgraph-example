# LangGraph 示例项目

这是一个简单的LangGraph示例项目，演示了如何使用StateGraph创建状态机工作流。

## 项目结构

- `01test/01.py` - 主要的LangGraph示例代码
- `requirements.txt` - 项目依赖
- `README.md` - 项目说明文档

## 功能说明

该项目包含一个简单的两步工作流：
1. step1: 设置x值为1
2. step2: 设置y值为x+1

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行示例

```bash
python 01test/01.py
```

## 技术栈

- Python
- LangGraph
- Pydantic