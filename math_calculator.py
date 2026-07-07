"""
数学计算器程序
支持加减乘除、幂运算、开方等，计算历史保存到文件
"""

import math
import os
from datetime import datetime

# 历史记录文件路径（与脚本同目录）
HISTORY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calc_history.txt")


def add(a, b):
    """加法运算"""
    result = a + b
    return f"{a} + {b} = {result}"


def subtract(a, b):
    """减法运算"""
    result = a - b
    return f"{a} - {b} = {result}"


def multiply(a, b):
    """乘法运算"""
    result = a * b
    return f"{a} × {b} = {result}"


def divide(a, b):
    """除法运算（含除零异常处理）"""
    if b == 0:
        raise ValueError("除数不能为零！")
    result = a / b
    return f"{a} ÷ {b} = {result}"


def power(a, b):
    """幂运算"""
    result = math.pow(a, b)
    return f"{a} ^ {b} = {result}"


def sqrt(a):
    """开方运算（含负数异常处理）"""
    if a < 0:
        raise ValueError("不能对负数开平方根！")
    result = math.sqrt(a)
    return f"√{a} = {result}"


def save_history(expression):
    """将计算记录追加写入历史文件"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {expression}\n")


def read_history():
    """从文件读取历史记录"""
    if not os.path.exists(HISTORY_FILE):
        return "暂无历史记录。"

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
        if not content:
            return "暂无历史记录。"
        return f"计算历史记录:\n{'-' * 50}\n{content}"
    except Exception as e:
        return f"读取历史记录失败: {e}"


def get_number(prompt):
    """获取用户输入的数值（含异常处理）"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("输入无效，请输入一个数字！")


def main():
    """主函数 - 菜单式计算器"""
    while True:
        print("\n" + "=" * 40)
        print("        数学计算器")
        print("=" * 40)
        print("1. 加法运算")
        print("2. 减法运算")
        print("3. 乘法运算")
        print("4. 除法运算")
        print("5. 幂运算")
        print("6. 开方运算")
        print("7. 查看历史记录")
        print("8. 退出")
        print("=" * 40)

        choice = input("请选择操作(1-8): ").strip()

        try:
            if choice == "1":
                a = get_number("请输入第一个数: ")
                b = get_number("请输入第二个数: ")
                result = add(a, b)
                save_history(result)
                print(result)

            elif choice == "2":
                a = get_number("请输入被减数: ")
                b = get_number("请输入减数: ")
                result = subtract(a, b)
                save_history(result)
                print(result)

            elif choice == "3":
                a = get_number("请输入第一个数: ")
                b = get_number("请输入第二个数: ")
                result = multiply(a, b)
                save_history(result)
                print(result)

            elif choice == "4":
                a = get_number("请输入被除数: ")
                b = get_number("请输入除数: ")
                result = divide(a, b)
                save_history(result)
                print(result)

            elif choice == "5":
                a = get_number("请输入底数: ")
                b = get_number("请输入指数: ")
                result = power(a, b)
                save_history(result)
                print(result)

            elif choice == "6":
                a = get_number("请输入一个数: ")
                result = sqrt(a)
                save_history(result)
                print(result)

            elif choice == "7":
                print("\n" + read_history())

            elif choice == "8":
                print("感谢使用数学计算器，再见！")
                break

            else:
                print("无效选项，请输入1-8之间的数字！")

        except ValueError as e:
            print(f"错误: {e}")
        except Exception as e:
            print(f"发生未知错误: {e}")

        input("\n按回车键继续...")


if __name__ == "__main__":
    main()
