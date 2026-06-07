class Student:
    """学生类，存储完整学生信息"""
    def __init__(self, student_id, name, gender, class_name, college):
        self.student_id = student_id
        self.name = name
        self.gender = gender
        self.class_name = class_name
        self.college = college

    def __str__(self):
        """用于随机点名时的简洁输出"""
        return f"{self.name} {self.student_id}"

    def full_info(self):
        """返回完整信息字符串，用于查询功能"""
        return (f"姓名: {self.name}\n"
                f"学号: {self.student_id}\n"
                f"性别: {self.gender}\n"
                f"班级: {self.class_name}\n"
                f"学院: {self.college}")