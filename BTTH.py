print("=== HỆ THỐNG QUẢN LÝ NHÂN SỰ ===")

while True:
    emp_count_input = input("Nhập số lượng nhân viên: ")
    if emp_count_input.isdigit():
        num_employees = int(emp_count_input)
        if num_employees > 0:
            break
        else:
            print("Số lượng nhân viên phải lớn hơn 0. Vui lòng nhập lại.")
    else:
        print("Vui lòng nhập một số nguyên dương hợp lệ!")

for i in range(1, num_employees + 1):
    print(f"--- Nhập thông tin nhân viên thứ {i} ---")
    emp_name = input("Nhập tên nhân viên: ")
    days_input = input("Nhập số ngày làm việc trong tháng (0 -> 22): ")
    
    if not days_input.isdigit():
        print("Dữ liệu không hợp lệ (Không phải số nguyên dương)!")
        continue
        
    working_days = int(days_input)
    if working_days < 0 or working_days > 22:
        print("Dữ liệu không hợp lệ (Số ngày làm việc phải từ 0 đến 22)!")
        continue

    print(f"\nKết quả đánh giá nhân viên: {emp_name}")

    if working_days == 0:
        print("- Nhân viên nghỉ toàn bộ tháng.")
    else:
        print("- Biểu đồ ngày làm việc: ", end="")
        for j in range(1, working_days + 1):
            print("*", end="")
        print()

    if working_days >= 18:
        print("- Đánh giá chuyên cần: Làm việc chăm chỉ")
    elif working_days < 10:
        print("- Đánh giá chuyên cần: Làm việc ít")
    else:
        print("- Đánh giá chuyên cần: Làm việc bình thường")

print("\n--- Kết thúc chương trình thống kê ---")