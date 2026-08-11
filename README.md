# 命令行聊天 Agent

一个从零开始的 Python 学习项目，通过 4 个渐进式 Block 构建一个能用的命令行 AI 聊天助手。

## 功能

- 多轮对话（AI 记住上下文）
- 聊天记录持久化保存（关掉程序再打开，对话还在）
- 上下文长度控制（防止超出模型限制）
- 错误处理（断网、API 异常不会崩溃）

## 技术栈

- Python 3.10+
- [DeepSeek API](https://platform.deepseek.com/)（大模型接口）
- `requests` 库（HTTP 请求）
- `json` 标准库（数据持久化）

## 项目结构

```
chat-agent/
├── README.md
├── requirements.txt
├── .gitignore
├── block1_basic_loop.py   # Block 1: 基础循环（复读机）
├── block2_api.py          # Block 2: 接入 AI API（单轮对话）
├── block3_memory.py       # Block 3: 多轮对话记忆
└── block4_complete.py     # Block 4: 完整版（保存历史+错误处理）
```

## 学习路线

| Block | 目标 | 新知识点 |
|-------|------|---------|
| Block 1 | 跑起来一个能对话的程序 | `input/print`、`while`、`if/else` |
| Block 2 | 从复读机变成真正的 AI | `import`、`def` 函数、字典、`requests` |
| Block 3 | AI 能记住之前聊过什么 | 列表 `list`、`list.append()` |
| Block 4 | 对话永久保存 + 出错不崩溃 | 文件读写、`json`、`try/except`、列表切片 |

## 快速开始

### 1. 安装依赖

```bash
pip install requests
```

### 2. 获取 API Key

1. 打开 https://platform.deepseek.com/
2. 注册账号（手机号即可，新用户送 500 万 token）
3. 左侧菜单 → "API Keys" → 创建
4. 复制你的 Key

### 3. 设置环境变量

**Windows (PowerShell):**
```powershell
$env:DEEPSEEK_API_KEY = "你的key"
```

**Linux / macOS:**
```bash
export DEEPSEEK_API_KEY="你的key"
```

### 4. 运行

```bash
python block4_complete.py
```

## 使用方法

```
========================================
  命令行聊天 Agent（Block 4 - 完整版）
  输入 'quit' 退出 | 输入 'clear' 清空历史
========================================
  [已加载 6 条历史记录]

你: 帮我解释一下什么是递归
Agent: 递归就是函数自己调用自己……

你: 能给个例子吗
Agent: 好的，比如计算阶乘……

你: quit
Agent: 再见！
```

| 命令 | 作用 |
|------|------|
| 直接输入文字 | 和 AI 对话 |
| `quit` | 退出程序 |
| `clear` | 清空所有聊天历史 |

## 学习笔记

这个项目是我在学习 Python 的过程中，通过实际动手构建的第一个 Agent 项目。从最简单的 `while` 循环开始，逐步加入 API 调用、内存管理、文件持久化和错误处理，最终完成了一个功能完整的命令行聊天助手。

每个 Block 只引入一组新知识点，确保每一步都能理解并运行通过。
