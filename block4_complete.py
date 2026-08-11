# ============================================================
# Block 4：保存历史 + 错误处理（完整版）
# 目标：关掉程序再打开，之前的对话还在；出错不崩溃
# 新知识点：文件读写 / json / try-except / 列表切片
# ============================================================

import requests
import os
import json   # 新增：用来把列表存成 JSON 文件

API_URL = "https://api.deepseek.com/v1/chat/completions"
API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
MODEL = "deepseek-chat"
HISTORY_FILE = "chat_history.json"   # 聊天记录保存的文件名
MAX_HISTORY = 20                      # 最多保留最近几条消息


# ====== 新增：两个文件读写函数 ======

def load_history():
    """从文件加载聊天历史，文件不存在就返回空列表"""
    # --- 新知识点1：try-except 错误处理 ---
    # try 里面放可能出错的代码
    # except 捕捉错误，不让程序崩溃
    try:
        # --- 新知识点2：文件读取 ---
        # with open(...) as f：打开文件，用完自动关闭
        # "r" 表示读模式，encoding="utf-8" 支持中文
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            # json.load() 把 JSON 文件读成 Python 列表
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        # 文件不存在（第一次运行）或文件内容损坏 → 返回空列表
        return []


def save_history(history):
    """把聊天历史保存到文件"""
    # "w" 表示写入模式（覆盖旧文件）
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        # json.dump() 把 Python 列表写成 JSON 文件
        # ensure_ascii=False：让中文正常显示，不变成 \uXXXX
        # indent=2：带缩进，方便人看
        json.dump(history, f, ensure_ascii=False, indent=2)


def call_api(messages):
    """调用大模型 API"""
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "model": MODEL,
        "messages": messages,
    }
    response = requests.post(API_URL, headers=headers, json=data)
    result = response.json()
    return result["choices"][0]["message"]["content"]


# ====== 主程序 ======

print("=" * 40)
print("  命令行聊天 Agent（Block 4 - 完整版）")
print("  输入 'quit' 退出 | 输入 'clear' 清空历史")
print("=" * 40)

# 启动时从文件加载历史记录
messages = load_history()

if messages:
    print(f"  [已加载 {len(messages)} 条历史记录]\n")
else:
    print("  [没有历史记录，全新对话]\n")

while True:
    user_input = input("你: ").strip()

    if not user_input:
        continue

    if user_input == "quit":
        print("Agent: 再见！")
        break

    if user_input == "clear":
        messages = []
        save_history(messages)    # 清空后也保存一下（把文件清空）
        print("Agent: [历史记录已清空]\n")
        continue

    # 用户消息加入历史
    messages.append({"role": "user", "content": user_input})

    # --- 新知识点3：列表切片 ---
    # messages[-20:] 表示取列表最后20个元素
    # 负数索引从末尾数：-1是最后一个，-20是倒数第20个
    # 这样即使聊了100条，也只发最近20条给AI，防止超出模型长度限制
    context = messages[-MAX_HISTORY:]

    try:
        reply = call_api(context)
        print(f"Agent: {reply}\n")

        # AI 回复也加入历史
        messages.append({"role": "assistant", "content": reply})

        # 每次对话后都保存，防止意外退出丢失
        save_history(messages)

    except Exception as e:
        # 出错了不崩溃，打印错误信息
        print(f"Agent: [出错了] {e}\n")
        # 把刚才加进去的用户消息撤回（因为没成功拿到回复）
        messages.pop()   # pop() 删除列表最后一个元素

print("程序已退出")
