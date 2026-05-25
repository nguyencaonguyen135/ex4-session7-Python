total_forms = int(input("Nhập số lượng phiếu đăng ký: "))

if total_forms <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")

else:
    for i in range(total_forms):

        print(f"\n--- Phiếu đăng ký {i + 1} ---")

        raw_input_data = input("Nhập thông tin đăng ký (Họ tên học viên | Tên khóa học | Mã học viên | Email): ")

        parts = raw_input_data.split("|")

        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_id = parts[2].strip().upper()
        email = parts[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm_code = (
            student_id + "_" + course_name.upper().replace(" ", "-")
        )

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên     : {student_name}")
        print(f"Khóa học     : {course_name}")
        print(f"Mã học viên  : {student_id}")
        print(f"Email        : {email}")
        print(f"Mã xác nhận  : {confirm_code}")