史浩楠-25361138-第二次人工智能导论作业
仓库链接：https://github.com/ducknya/-
1.直接让AI生成了要求代码
2.通过提供完整的学生名单，完善了代码
3.第一次生成代码时,AI所生成的准考证与考场安排不对。后来经过提示成功更改
4.    def generate_admission_tickets(self):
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
