# Phân tích:
# Input
# branch_count: số lượng chi nhánh (kiểu int)
# Mỗi chi nhánh có 2 lớp học
# student_count: số học viên đi học của từng lớp (kiểu int)
# Output
# Thông báo lỗi nếu nhập số học viên âm.
# Thông báo lớp vắng toàn bộ nếu số học viên bằng 0.
# Trạng thái lớp học:

# Giai pháp:
# Sử dụng:
# Vòng lặp for để duyệt các chi nhánh.
# Vòng lặp for để duyệt 2 lớp của mỗi chi nhánh.
# Vòng lặp while để yêu cầu nhập lại khi số học viên âm.
# continue để bỏ qua đánh giá khi lớp vắng toàn bộ.

# Các bước thực hiện:
# Nhập số lượng chi nhánh.
# Duyệt từng chi nhánh.
# Với mỗi chi nhánh, duyệt 2 lớp.
# Nhập số học viên.
# Nếu âm → nhập lại.
# Nếu bằng 0 → thông báo và bỏ qua đánh giá.
# Nếu lớn hơn 0 → đánh giá trạng thái lớp.
# In kết quả ngay sau khi nhập.

# Pseudocode
# Nhập branch_count
# Lặp branch từ 1 đến branch_count
#     In tên chi nhánh
#     Lặp classroom từ 1 đến 2
#         Lặp vô hạn
#             Nhập student_count
#             Nếu student_count < 0
#                 In thông báo lỗi
#                 Nhập lại
#             Ngược lại
#                 Thoát vòng lặp nhập
#         Nếu student_count == 0
#             In lớp vắng toàn bộ
#             Tiếp tục lớp tiếp theo
#         Nếu student_count >= 20
#             In lớp học ổn định
#         Ngược lại
#             In lớp cần được nhắc nhở theo dõi

# Phần code:
branch_count = int(input("Nhập số lượng chi nhánh: "))
for branch in range(1, branch_count + 1):

    print(f"Chi nhánh {branch}:")
    for classroom in range(1, 3):
        while True:
            student_count = int(
                input(
                    f"Nhập số học viên đi học của lớp {classroom}: "
                )
            )
            if student_count < 0:
                print(
                    "Số học viên không hợp lệ. Vui lòng nhập lại."
                )
            else:
                break
        if student_count == 0:
            print(
                "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
            )
            continue
        if student_count >= 20:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                f"Lớp học ổn định"
            )
        else:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                f"Lớp cần được nhắc nhở theo dõi"
            )