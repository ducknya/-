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
        """从文件读取学生信息（自动跳过标题行，解析多列数据）"""
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                lines = f.readlines()
        except FileNotFoundError:
            print(f"错误：找不到文件 '{self.filename}'，请确认文件存在于程序根目录。")
            exit(1)

        # 跳过标题行（第一行通常包含"序号"等非数字内容）
        if not lines:
            print("错误：学生名单文件为空。")
            exit(1)
        
        start_idx = 0
        first_parts = lines[0].strip().split()
        # 如果第一个元素不能转换为整数，则认为是标题行，从第二行开始读取
        try:
            int(first_parts[0])
        except (ValueError, IndexError):
            start_idx = 1

        for line in lines[start_idx:]:
            line = line.strip()
            if not line:
                continue
            parts = line.split()  # 按任意空白字符分割
            if len(parts) >= 6:
                # 格式：序号 姓名 性别 班级 学号 学院
                # 索引  0    1    2    3    4    5
                student_id = parts[4]
                name = parts[1]
                gender = parts[2]
                class_name = parts[3]
                college = parts[5]
                self.students.append(Student(student_id, name, gender, class_name, college))
            else:
                print(f"警告：忽略格式不正确的行：{line}")

        if not self.students:
            print("错误：未读取到任何有效学生数据。")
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

        selected = random.sample(self.students, num)
        print("\n本次随机点名结果：")
        for i, stu in enumerate(selected, start=1):
            print(f"{i}.{stu.name} {stu.student_id}")

    def generate_exam_arrangement(self):
        """生成考场安排表"""
        shuffled = self.students[:]
        random.shuffle(shuffled)

        self.arranged_students = []
        with open("考场安排表.txt", 'w', encoding='utf-8') as f:
            for idx, stu in enumerate(shuffled, start=1):
                self.arranged_students.append((idx, stu))
                f.write(f"{idx},{stu.name},{stu.student_id}\n")

        print("考场安排表已生成，文件保存为【考场安排表.txt】。")

    def generate_admission_tickets(self):
        """生成准考证文件"""
        if not self.arranged_students:
            print("尚未生成考场安排，请先执行功能3生成考场安排表。")
            return

        os.makedirs("准考证", exist_ok=True)

        for seat, stu in self.arranged_students:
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
