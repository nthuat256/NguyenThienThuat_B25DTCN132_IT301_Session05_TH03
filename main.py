"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express."""
from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def read_text(prompt):
    """Đọc dữ liệu; nếu hết dữ liệu đầu vào thì trả về lựa chọn thoát."""
    try:
        return input(prompt)
    except EOFError:
        return "5"


def check_menu():
    """Menu phụ kiểm tra một mã hoặc tính chữ số kiểm tra."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = read_text("Chọn: ")

    if choice == "1":
        code_text = read_text("Mã vận đơn: ")
        try:
            code = normalize(code_text)
            if is_valid(code):
                print(f"Mã {code} hợp lệ.")
            else:
                print(f"Mã {code} sai chữ số kiểm tra.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif choice == "2":
        body = read_text("9 chữ số đầu: ").strip()
        if len(body) != 9 or not body.isascii() or not body.isdigit():
            print("Lỗi: Cần đúng 9 chữ số")
        else:
            print(f"Mã đầy đủ: JT{body}{check_digit(body)}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Chạy menu chính đến khi người dùng chọn thoát."""
    parcels = make_parcels()

    while True:
        show_menu()
        choice = read_text("Chọn chức năng (1-5): ")

        if choice == "1":
            check_menu()
        elif choice == "2":
            code_text = read_text("Mã vận đơn: ")
            name = read_text("Người nhận: ")
            try:
                parcel = receive(parcels, code_text, name)
                print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            raw_codes = read_text("Nhập các mã, cách nhau bởi dấu phẩy: ")
            if raw_codes.strip() == "":
                codes = []
            else:
                codes = raw_codes.split(",")

            bad_codes = invalid_codes(codes)
            valid_count = len(codes) - len(bad_codes)
            print(f"Hợp lệ {valid_count}/{len(codes)} mã.")
            if bad_codes:
                print("Mã sai: " + ", ".join(bad_codes))
        elif choice == "4":
            print("Danh sách đơn đã nhận:")
            for index, parcel in enumerate(parcels, start=1):
                print(f"{index}. {parcel[0]} | {parcel[1]}")
        elif choice == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
