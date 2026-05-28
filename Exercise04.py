# Nhập số lượng chi nhánh
branch_count = int(input("Nhập số lượng chi nhánh: "))

# Mỗi chi nhánh có 2 lớp học
class_count = 2

# Duyệt từng chi nhánh
for branch in range(1, branch_count + 1):
    print(f"\n===== CHI NHÁNH {branch} =====")

    # Duyệt từng lớp học
    for classroom in range(1, class_count + 1):

        # Kiểm tra nhập dữ liệu hợp lệ
        while True:
            attendance_count = int(
                input(
                    f"Nhập số học viên đi học của lớp {classroom}: "
                )
            )

            # Edge case: số âm
            if attendance_count < 0:
                print(
                    "Số học viên không hợp lệ. "
                    "Vui lòng nhập lại."
                )
            else:
                break

        # Edge case: lớp vắng toàn bộ
        if attendance_count == 0:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
            )
            continue

        # Kiểm tra trạng thái lớp học
        if attendance_count >= 20:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                "Lớp học ổn định"
            )
        else:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                "Lớp cần được nhắc nhở theo dõi"
            )