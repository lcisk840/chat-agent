# ============================================================
# Block 2：接入大模型 API
# 目标：从复读机变成真正的 AI 对话（单轮，暂不记上下文）
# 新知识点：import / def 函数 / 字典 / requests 库
# ============================================================

# --- 新知识点1：import 导入工具库 ---
# requests 是一个第三方库，用来发网络请求
# 就像你手机上装了个 App 用来打电话，Python 装 requests 用来发 HTTP 请求
import requests
import os


# --- 新知识点2：配置信息（变量） ---
# 这些是调用 API 需要的信息，先写好，后面直接用
API_URL = "https://api.deepseek.com/v1/chat/completions"
API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
MODEL = "deepseek-chat"   # 用哪个模型


# --- 新知识点3：def 定义函数 ---
# 函数就是把一段代码打包起来，起个名字，后面可以反复调用
# 就像菜谱：写一次做法，以后说菜名就能做
def call_api(user_text):
    """把用户说的话发给大模型，拿回 AI 的回复"""

    # --- 新知识点4：字典 dict ---
    # 字典就是用大括号 {} 包起来的键值对
    # 格式：{"键": "值", "键2": "值2"}
    # 像通讯录：{"张三": "13800138000", "李四": "13900139000"}

    # headers：告诉服务器"我是谁、数据什么格式"
    headers = {
        "Authorization": f"Bearer {API_KEY}",  # 认证：你的 API Key
        "Content-Type": "application/json",     # 数据格式：JSON
    }

    # data：告诉模型"用哪个模型、聊什么内容"
    # messages 是一个列表，里面放字典
    # role="user" 表示这是用户说的话，content 是具体内容
    data = {
        "model": MODEL,
        "messages": [
            {"role": "user", "content": user_text}
        ],
    }

    # 发送 POST 请求（就像填表提交）
    response = requests.post(API_URL, headers=headers, json=data)

    # 把返回的 JSON 数据解析成 Python 字典
    result = response.json()

    # 从返回结果里一层一层取出回复文本
    # result 是个字典 → 取 "choices" 键得到列表 → 取第0个元素 → 取 "message" → 取 "content"
    reply = result["choices"][0]["message"]["content"]
    return reply


# --- 下面是 Block 1 的循环，改了一行 ---
print("=" * 40)
print("  命令行聊天 Agent（Block 2 - AI 版）")
print("  输入 'quit' 退出")
print("=" * 40)

while True:
    user_input = input("你: ").strip()

    if not user_input:
        continue

    if user_input == "quit":
        print("Agent: 再见！")
        break

    # ↓↓↓ Block 1 这里是 print(f"你说的是{user_input}")
    # ↓↓↓ 现在改成调用 AI
    reply = call_api(user_input)
    print(f"Agent: {reply}")

print("程序已退出")
