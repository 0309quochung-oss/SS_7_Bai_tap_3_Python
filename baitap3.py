raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        print(raw_data)

    elif choice == "2":
        print(f"\n{'ID':<10}{'HỌ TÊN':<20}{'SĐT':<20}{'PHÒNG BAN':<10}")

        employees = raw_data.split("|")

        for employee in employees:
            info = employee.split(";")

            emp_id = info[0].strip().upper()
            name = info[1].strip().title()
            phone = info[2].strip().replace("-", "")
            department = info[3].strip().upper()

            if phone.isdigit():
                phone = "******" + phone[6:]
            else:
                phone = "Invalid Format"

            print(f"{emp_id:<10}{name:<20}{phone:<20}{department:<10}")

    elif choice == "3":
        search_id = input("Nhập mã nhân viên: ").strip().upper()

        found = False

        employees = raw_data.split("|")

        for employee in employees:
            info = employee.split(";")

            emp_id = info[0].strip().upper()
            name = info[1].strip().title()
            phone = info[2].strip().replace("-", "")
            department = info[3].strip().upper()

            if phone.isdigit():
                phone = "******" + phone[6:]
            else:
                phone = "Invalid Format"

            if emp_id == search_id:
                print("\nThông tin nhân viên:")
                print("ID:", emp_id)
                print("Họ tên:", name)
                print("SĐT:", phone)
                print("Phòng ban:", department)
                found = True
                break

        if found == False:
            print("Không tìm thấy nhân viên")

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")