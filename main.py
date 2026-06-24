class Student:
    def __init__(self, id, name, theory_score, practice_score, assignment_score):
        self.id = id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.assignment_score = assignment_score
        self.average_score = self.calculate_average
        self.academic_type = self.classify_academic

    def calculate_average(self):
        self.average_score = (self.theory_score * 0.4) + (self.practice_score * 0.4) + (self.assignment_score)

    def classify_academic(self):
        if self.average_score >= 5.0:
            self.academic_type = "Trung bình"
        elif self.average_score >= 6.5:
            self.academic_type = "Khá"
        elif self.average_score >= 8.0:
            self.academic_type = "Giỏi"
        else:
            self.academic_type = "Yếu"

class StudentManager:
    def __init__(self):
        self.students = []

    def display_students(self):
       pass

    def add_student(self):
        student_id = input("Nhập mã sinh viên: ")
        student_name = input("Nhập tên sinh viên: ")
        new_theory_score = input("Nhập điểm lý thuyết: ")
        new_practice_score = input("Nhập điểm thực hành: ")
        new_assignment_score = input("Nhập điểm bài tập: ")

        student = Student(
            id = student_id,
            name = student_name,
            theory_score = new_theory_score,
            practice_score = new_practice_score,
            assignment_score = new_assignment_score
        )
        self.students.append(student)
    def update_score(self):
        student_id = input("Nhập mã sinh viên cần cập nhật: ")
        for student in self.students:
            if student['id'] == student_id:
                new_theory_score = input("Nhập điểm lý thuyết: ")
                new_practice_score = input("Nhập điểm thực hành: ")
                new_assignment_score = input("Nhập điểm bài tập: ")
                
                student['theory_score'] = new_theory_score
                student['practice_score'] = new_practice_score
                student['assignment_score'] = new_assignment_score
            else:
                print("Không tìm thấy sinh viên cần cập nhật")
                break
    def delete_student(self):
        student_id = input("Nhập mã sinh viên cần xóa: ")
        for student in self.students:
            if student['id'] == student_id:
                choice = input("Bạn có chắc chắn muốn xóa sinh viên này không? (Y/N)").lower()
                match choice:
                    case "y":
                        self.students.remove(student['id'])
                    case "n":
                        print("Hủy thao tác!")
                    case _:
                        print("Lựa chọn không hợp lệ!")

            else:
                print("Không tìm thấy sinh viên cần cập nhật")
                break

    # def find_student(self):
    #     student_name = input("Nhập tên sinh viên cần tìm: ").lower()

def main():
    student_manager = StudentManager()
    while True:
        print(f"MENU".center(20, "="))
        print("1. Hiển thị danh sách sinh viên")
        print("2. Thêm sinh viên")
        print("3. Cập nhật điểm sinh viên")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Thoát chương trình")
        print("="*20)

        user_choice = input("Nhập lựa chọn của bạn: ")

        match user_choice:
            case "1":
                student_manager.display_students()
            case "2":
                student_manager.add_student()
            case "3":
                student_manager.update_score()
            case "4":
                student_manager.delete_student()
            case "5":
                pass
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lí sinh viên! \n")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn lại! \n")

main()