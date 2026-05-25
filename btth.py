raw_input = '  nGuyen vaN aN ; 2004  '

while True:
    print("""
    ===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
    1. Hiển thị chuỗi dữ liệu gốc
    2. Chuẩn hóa Họ tên và tính Tuổi
    3. Tạo Mã ID và Email tự động
    4. Thoát chương trình
    =====================================""")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    match choice:
        case "1":
            print(f"\nChuỗi dữ liệu gốc: '{raw_input}'")
            
        case "2":
            parsed_data = raw_input.split(";")
            normalized_name = parsed_data[0].strip().title()
            current_age = 2026 - int(parsed_data[1])
            
            print("\n[KẾT QUẢ CHUẨN HOÁ DỮ LIỆU]:")
            print(f'Họ và tên: {normalized_name}')
            print(f'Tuổi hiện tại: {current_age} tuổi')
            
        case "3":
            parsed_data = raw_input.split(";")
            raw_name = parsed_data[0].strip()
            birth_year = parsed_data[1].strip()
            
            name_words = raw_name.split()
            last_name = name_words[0]
            middle_name = name_words[1]
            first_name = name_words[2]
            
            auto_email = f"{(last_name[0] + middle_name[0] + first_name).lower()}@company.com"
            auto_id = f"{first_name.upper()}{birth_year[2:]}"
            normalized_name = raw_name.title()

            print("\n=========================================")
            print("             THẺ THÀNH VIÊN              ")
            print("=========================================")
            print(f"Họ & Tên    : {normalized_name}")
            print(f"Mã Số ID    : {auto_id}")
            print(f"Email       : {auto_email}")
            print("=========================================")
        case "4":
            print("\nChương trình đã dừng! Chào tạm biệt.")
            break
            
        case _:
            print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")