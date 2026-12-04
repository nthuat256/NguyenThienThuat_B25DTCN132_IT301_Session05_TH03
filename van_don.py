"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express."""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa bằng đệ quy."""
    if text == "":
        return ""

    first = text[0]
    if first == " " or first == "-":
        return clean(text[1:])
    return first.upper() + clean(text[1:])


def luhn_sum(digits, double):
    """Tính tổng Luhn từ phải sang trái bằng đệ quy."""
    if digits == "":
        return 0

    value = int(digits[-1])
    if double:
        value *= 2
        if value > 9:
            value -= 9

    return value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Tính chữ số kiểm tra cho 9 chữ số đầu."""
    total = luhn_sum(body + "0", False)
    return (10 - total % 10) % 10


def normalize(text):
    """Làm sạch mã và kiểm tra mã gồm JT cùng 10 chữ số ASCII."""
    code = clean(text)
    if len(code) != 12 or not code.startswith("JT"):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    digits = code[2:]
    if not digits.isascii() or not digits.isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return code


def is_valid(code):
    """Kiểm tra chữ số cuối của mã đã được chuẩn hóa."""
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """Lọc mã sai theo thứ tự, giữ nội dung gốc và bỏ khoảng trắng hai đầu."""
    if codes == []:
        return []

    original = codes[0].strip()
    try:
        code = normalize(original)
        valid = is_valid(code)
    except ValueError:
        valid = False

    rest = invalid_codes(codes[1:])
    if valid:
        return rest
    return [original] + rest


def receive(parcels, code_text, name):
    """Nhận đơn mới; nếu dữ liệu sai thì báo ValueError và không thay đổi danh sách."""
    code = normalize(code_text)
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    # Kiểm tra trùng mã đã nhận.
    def already_received(index):
        if index >= len(parcels):
            return False
        if parcels[index][0] == code:
            return True
        return already_received(index + 1)

    if already_received(0):
        raise ValueError(f"Mã {code} đã được nhận")

    receiver = name.strip()
    if receiver == "":
        raise ValueError("Người nhận không được để trống")

    parcel = [code, receiver]
    parcels.append(parcel)
    return parcel
