"""
学生成绩管理系统
使用字典存储学生信息，支持成绩录入、查询、统计功能
"""


def display_menu():
    """显示菜单"""
    print("\n" + "=" * 40)
    print("       学生成绩管理系统")
    print("=" * 40)
    print("1. 录入学生成绩")
    print("2. 查询学生成绩")
    print("3. 统计成绩（平均分/最高分/最低分）")
    print("4. 显示所有学生")
    print("5. 退出系统")
    print("=" * 40)


def input_student(students):
    """录入学生信息"""
    print("\n--- 录入学生成绩 ---")
    student_id = input("请输入学号: ").strip()
    if student_id in students:
        print(f"学号 {student_id} 已存在！")
        return

    name = input("请输入姓名: ").strip()
    subjects = ["语文", "数学", "英语"]
    scores = {}
    for subject in subjects:
        while True:
            try:
                score = float(input(f"请输入{subject}成绩(0-100): "))
                if 0 <= score <= 100:
                    scores[subject] = score
                    break
                else:
                    print("成绩应在0-100之间，请重新输入！")
            except ValueError:
                print("请输入有效的数字！")

    students[student_id] = {"姓名": name, "成绩": scores}
    print(f"学生 {name}（学号: {student_id}）成绩录入成功！")


def query_student(students):
    """查询学生成绩"""
    print("\n--- 查询学生成绩 ---")
    if not students:
        print("系统中暂无学生数据！")
        return

    student_id = input("请输入要查询的学号: ").strip()
    if student_id not in students:
        print(f"未找到学号为 {student_id} 的学生！")
        return

    info = students[student_id]
    print(f"\n姓名: {info['姓名']}")
    print(f"学号: {student_id}")
    print("各科成绩:")
    for subject, score in info["成绩"].items():
        print(f"  {subject}: {score}分")


def show_statistics(students):
    """统计成绩"""
    print("\n--- 成绩统计 ---")
    if not students:
        print("系统中暂无学生数据！")
        return

    print("1. 统计全班成绩")
    print("2. 统计指定学生成绩")
    choice = input("请选择(1-2): ").strip()

    if choice == "1":
        all_scores = []
        for sid, info in students.items():
            all_scores.extend(info["成绩"].values())

        if not all_scores:
            print("暂无成绩数据！")
            return

        avg = sum(all_scores) / len(all_scores)
        max_score = max(all_scores)
        min_score = min(all_scores)

        print(f"\n全班成绩统计:")
        print(f"  总成绩数: {len(all_scores)}")
        print(f"  平均分: {avg:.2f}")
        print(f"  最高分: {max_score}")
        print(f"  最低分: {min_score}")

    elif choice == "2":
        student_id = input("请输入学号: ").strip()
        if student_id not in students:
            print(f"未找到学号为 {student_id} 的学生！")
            return

        info = students[student_id]
        scores = list(info["成绩"].values())
        avg = sum(scores) / len(scores)

        print(f"\n{info['姓名']}的成绩统计:")
        print(f"  平均分: {avg:.2f}")
        print(f"  最高分: {max(scores)}")
        print(f"  最低分: {min(scores)}")
    else:
        print("无效选择！")


def show_all_students(students):
    """显示所有学生"""
    print("\n--- 所有学生列表 ---")
    if not students:
        print("系统中暂无学生数据！")
        return

    print(f"\n{'学号':<15}{'姓名':<10}{'语文':<8}{'数学':<8}{'英语':<8}")
    print("-" * 49)
    for sid, info in students.items():
        s = info["成绩"]
        print(f"{sid:<15}{info['姓名']:<10}{s['语文']:<8}{s['数学']:<8}{s['英语']:<8}")
    print(f"\n共 {len(students)} 名学生")


def main():
    """主函数 - 菜单式操作界面"""
    students = {}  # 字典存储所有学生信息

    while True:
        display_menu()
        choice = input("请选择操作(1-5): ").strip()

        if choice == "1":
            input_student(students)
        elif choice == "2":
            query_student(students)
        elif choice == "3":
            show_statistics(students)
        elif choice == "4":
            show_all_students(students)
        elif choice == "5":
            print("感谢使用学生成绩管理系统，再见！")
            break
        else:
            print("无效选项，请输入1-5之间的数字！")

        input("\n按回车键继续...")


if __name__ == "__main__":
    main()
