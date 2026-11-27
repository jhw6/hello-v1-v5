# hello.py
# 我的第一个程序：打印问候语

def say_hello(name):
    """向指定的人说你好"""
    return f"你好，{name}！欢迎使用 Git + GiteeV4-1！"

if __name__ == "__main__":
    # 主程序入口
    user_name = input("请输入你的名字：")
    message = say_hello(user_name)
    print(message)
    print("当前时间：2026-11-25")