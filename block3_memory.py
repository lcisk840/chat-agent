# ============================================================
# Block 3：多轮对话记忆
# 目标：AI 能记住之前聊过什么（存在内存里，关程序就没了）
# 新知识点：列表 list / list.append() / 给函数传列表
# ============================================================

import requests
import os

API_URL = "https://api.deepseek.com/v1/chat/completions"
API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
MODEL = "deepseek-chat"


def call_api(messages):
    """调用大模型 API，传入消息列表，返回回复文本"""
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "model": MODEL,
        "messages": messages,   # ← 直接把整个对话历史传进去
    }
    response = requests.post(API_URL, headers=headers, json=data)
    result = response.json()
    return result["choices"][0]["message"]["content"]


# ====== 下面是 Block 3 的新东西 ======

print("=" * 40)
print("  命令行聊天 Agent（Block 3 - 记忆版）")
print("  输入 'quit' 退出 | 输入 'clear' 清空记忆")
print("=" * 40)

# --- 新知识点1：列表 list ---
# 列表用方括号 [] 表示，用来存一排有序的数据
# 空列表就像一个空盒子，后面往里面放东西
messages = []   # 这就是 AI 的"记忆"，一开始是空的

while True:
    user_input = input("你: ").strip()

    if not user_input:
        continue

    if user_input == "quit":
        print("Agent: 再见！")
        break

    # 新增：清空记忆的命令
    if user_input == "clear":
        messages = []          # 把记忆清空（重新拿个空盒子）
        print("Agent: [记忆已清空]\n")
        continue

    # --- 新知识点2：list.append() 往列表末尾添加元素 ---
    # 把用户说的话存成字典，加到 messages 列表里
    # append 的意思是"追加"，就像往购物车里一件一件加商品
    messages.append({"role": "user", "content": user_input})

    # 把完整的对话历史发给 AI
    # AI 会看到之前所有的对话，所以它能"记住"上下文
    reply = call_api(messages)
    print(f"Agent: {reply}\n")

    # 把 AI 的回复也存进列表，下次对话时 AI 能看到自己之前说过什么
    messages.append({"role": "assistant", "content": reply})

print("程序已退出")
