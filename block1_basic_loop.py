# ============================================================
# Block 1：最简版聊天循环
# 目标：跑起来一个能对话的程序（暂时是复读机）
# 知识点：input / print / while / if-else
# ============================================================

# --- 1. 打印欢迎信息 ---
# print() 就是往屏幕上输出文字
print("=" * 40)
print("  命令行聊天 Agent（Block 1 - 复读机版）")
print("  输入 'quit' 退出")
print("=" * 40)

# --- 2. 主循环 ---
# while True 表示"一直循环"，直到遇到 break 才停
while True:
    # input() 会停住程序，等用户输入，按回车后把输入内容返回
    # .strip() 去掉首尾的空格（防止用户不小心多按了空格）
    user_input = input("你: ").strip()

    # if/elif/else：条件判断，从上往下检查，命中一个就跳出去
    # 如果用户什么都没输入（空字符串），跳过本轮
    if not user_input:
        continue  # continue = 跳过本次循环剩下的代码，直接回到 while

    # 如果用户输入 quit，退出程序
    if user_input == "quit":
        print("Agent: 再见！")
        break  # break = 直接跳出 while 循环，程序结束

    # 正常情况：原样回复（下一块会换成真正的 AI 回复）
    print(f"Agent: 你说的是「{user_input}」")

# 程序走到这里说明 break 了，循环已结束
print("程序已退出")
