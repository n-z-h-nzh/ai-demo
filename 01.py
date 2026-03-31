"""
人工智能原理及应用 - 课程项目
AI 智能对话助手
"""

import random
import datetime

# ==================== 在这里修改你的信息 ====================
STUDENT_ID = "202335020632"      
STUDENT_NAME = "聂子昊"         
# ===========================================================

def show_header():
    """显示程序标题和个人信息"""
    print("=" * 60)
    print("🤖 AI 智能对话助手")
    print("=" * 60)
    print(f"📚 课程：人工智能原理及应用")
    print(f"🎓 学号：{STUDENT_ID}")
    print(f"👨‍🎓 姓名：{STUDENT_NAME}")
    print("=" * 60)
    print()

def ai_response(user_input):
    """AI智能回答函数"""
    user_input = user_input.lower()
    
    # 问候相关
    if any(word in user_input for word in ["你好", "嗨", "hi", "hello"]):
        return "你好呀！很高兴认识你！有什么可以帮你的吗？"
    
    # 问名字
    elif "名字" in user_input:
        return f"我叫小AI，是你的智能助手！{STUDENT_NAME}同学，今天想聊什么？"
    
    # 问时间
    elif "时间" in user_input or "几点" in user_input:
        now = datetime.datetime.now()
        return f"现在是 {now.strftime('%H:%M:%S')}"
    
    # 问日期
    elif "日期" in user_input or "今天" in user_input:
        now = datetime.datetime.now()
        return f"今天是 {now.strftime('%Y年%m月%d日')}"
    
    # 问天气
    elif "天气" in user_input:
        weathers = ["晴天☀️", "多云⛅", "下雨🌧️", "下雪❄️"]
        return f"根据AI预测，今天是{random.choice(weathers)}，记得带伞哦！"
    
    # 心情不好
    elif any(word in user_input for word in ["难过", "伤心", "不开心", "糟糕"]):
        responses = [
            "别难过，一切都会好起来的！",
            "抱抱你~ 要不要聊点开心的？",
            "我理解你的感受，要相信明天会更好！"
        ]
        return random.choice(responses)
    
    # 心情很好
    elif any(word in user_input for word in ["开心", "高兴", "棒", "真好"]):
        responses = [
            "太好了！继续保持好心情！",
            "为你感到开心！今天真是美好的一天！",
            "真棒！好心情会传染的！"
        ]
        return random.choice(responses)
    
    # 问AI能做什么
    elif any(word in user_input for word in ["能做什么", "功能", "会什么"]):
        return """我可以：
1. 和你聊天对话
2. 告诉你当前时间
3. 告诉你今天是几号
4. 预测天气（随机版）
5. 安慰不开心的小伙伴
6. 和你分享快乐！试试问问我天气或时间吧！"""
    
    # 再见
    elif any(word in user_input for word in ["再见", "拜拜", "88", "bye"]):
        return f"再见啦{STUDENT_NAME}！期待下次和你聊天！👋"
    
    # 默认回答
    else:
        responses = [
            f"嗯... {STUDENT_NAME}同学，你能说得更清楚一点吗？",
            "这个问题我还在学习中，能换个问题吗？",
            "很有意思的话题！能再具体说说吗？",
            "我是个小AI，还在学习中，要不我们聊聊天气？"
        ]
        return random.choice(responses)

def main():
    """主程序"""
    show_header()
    
    print("💡 小提示：输入 '退出' 或 'exit' 可以结束对话")
    print("💡 你可以问我时间、日期、天气，或者和我聊天")
    print()
    
    # 第一次打招呼
    print("小AI：你好！我是你的智能助手，今天想聊什么？")
    
    # 对话循环
    while True:
        # 获取用户输入
        user_input = input("\n你：")
        
        # 检查是否退出
        if user_input.lower() in ["退出", "exit", "quit", "q"]:
            print("\n小AI：再见啦！祝你今天愉快！👋")
            break
        
        # 检查是否空输入
        if not user_input.strip():
            print("小AI：怎么不说话啦？输入点什么吧~")
            continue
        
        # AI生成回答
        response = ai_response(user_input)
        
        # 显示回答
        print(f"小AI：{response}")

# 运行程序
if __name__ == "__main__":
    main()