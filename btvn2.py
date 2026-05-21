# # code cũ
# branch_count = int( input( "Nhập so lượng chi nhanh: "))
# class_count = int(input( "Nhập so lớp học của moi chi nhanh: "))

# total_students = 0

# for branch in range(1, branch_count + 1):
#     print(f"\nChi nhanh {branch}")

# for classroom in range(1, class_count + 1):
#     student_count = int( input(f"Nhập sổ học viên lớp {classroom}: "))
#     total_students += student_count

# print(f"Chi nhanh {branch}: {total_students} học viên")

# code mới
branch_count = int( input( "Nhập so lượng chi nhanh: "))
class_count = int(input( "Nhập so lớp học của moi chi nhanh: "))


for branch in range(1, branch_count + 1):
    print(f"\nChi nhanh {branch}")
    total_students = 0

    for classroom in range(1, class_count + 1):
        student_count = int( input(f"Nhập sổ học viên lớp {classroom}: "))
        total_students += student_count

    print(f"Chi nhanh {branch}: {total_students} học viên")