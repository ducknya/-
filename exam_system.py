import os
import random
from student import Student


class ExamSys:
    """学生信息与考场管理系统"""
    def __init__(self, filename="人工智能编程语言学生名单.txt"):
        self.students = []          # 所有学生列表
        self.arranged_students = [] # 考场安排结果，元素为(座位号, Student)
        self.filename = filename
        self.load_students()

    def load_students(self):
        """从文件读取学生信息"""
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    parts = line.split()  # 按空白字符拆分，适应空格或制表符
                    if len(parts) >= 2:
                        student_id = parts[0]
                        name = parts[1]
                        self.students.append(Student(student_id, name))
        except FileNotFoundError:
            print(f"错误：找不到文件 '{self.filename}'，请确认文件存在于程序根目录。")
            exit(1)

    def find_student(self):
        """查询学生信息"""
        sid = input("请输入要查询的学号：").strip()
        for stu in self.students:
            if stu.student_id == sid:
                print("\n查询结果：")
                print(stu.full_info())
                return
        print("未找到该学号对应的学生，请检查输入是否正确。")

    def random_roll_call(self):
        """随机点名"""
        try:
            num_str = input("请输入需要点名的学生数量：").strip()
            num = int(num_str)
        except ValueError:
            print("错误：输入的不是有效的数字，请重新输入。")
            return

        if num <= 0:
            print("错误：点名数量必须大于0。")
            return
        if num > len(self.students):
            print(f"错误：点名数量不能超过学生总人数（当前学生总数：{len(self.students)}）。")
            return

        # 随机选取不重复学生
        selected = random.sample(self.students, num)
        print("\n本次随机点名结果：")
        for i, stu in enumerate(selected, start=1):
            print(f"{i}.{stu.name} {stu.student_id}")

    def generate_exam_arrangement(self):
        """生成考场安排表"""
        # 打乱学生顺序
        shuffled = self.students[:]
        random.shuffle(shuffled)

        # 生成座位号从1开始的安排
        self.arranged_students = []
        with open("考场安排表.txt", 'w', encoding='utf-8') as f:
            for idx, stu in enumerate(shuffled, start=1):
                self.arranged_students.append((idx, stu))
                f.write(f"{idx},{stu.name},{stu.student_id}\n")

        print("考场安排表已生成，文件保存为【考场安排表.txt】。")

    def generate_admission_tickets(self):
        """生成准考证文件"""
        # 检查是否已生成考场安排
        if not self.arranged_students:
            print("尚未生成考场安排，请先执行功能3生成考场安排表。")
            return

        # 创建准考证文件夹（若已存在不会报错）
        os.makedirs("准考证", exist_ok=True)

        for seat, stu in self.arranged_students:
            # 文件名用两位数字，如 01.txt
            filename = f"准考证/{seat:02d}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"考场座位号:{seat}\n")
                f.write(f"姓名:{stu.name}\n")
                f.write(f"学号:{stu.student_id}\n")

        print("准考证文件已全部生成，保存在【准考证】文件夹中。")

    def run(self):
        """系统主菜单循环"""
        while True:
            print("\n===== 学生信息与考场管理系统 =====")
            print("1. 查询学生信息")
            print("2. 随机点名")
            print("3. 生成考场安排表")
            print("4. 生成准考证文件")
            print("+------------------------------------")
            print("0. 退出系统")
            choice = input("请输入功能编号：").strip()

            if choice == '1':
                self.find_student()
            elif choice == '2':
                self.random_roll_call()
            elif choice == '3':
                self.generate_exam_arrangement()
            elif choice == '4':
                self.generate_admission_tickets()
            elif choice == '0':
                print("感谢使用，再见！")
                break
            else:
                print("功能编号不存在，请正确输入功能编号（0~4）：")
