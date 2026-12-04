# PHÂN TÍCH – J&T Waybill Check CLI

## 1. Phân tích input/output

### Chức năng 1 – Kiểm tra mã vận đơn

- **Input:** lựa chọn menu phụ `1` hoặc `2`.
- **Trường hợp kiểm tra mã:** nhập một chuỗi mã vận đơn. Chương trình làm sạch bằng cách bỏ dấu cách, dấu gạch ngang và đổi chữ thường thành chữ hoa.
  - Mã đúng dạng và đúng Luhn: `Mã <mã> hợp lệ.`
  - Mã đúng dạng nhưng sai Luhn: `Mã <mã> sai chữ số kiểm tra.`
  - Thiếu/thừa ký tự, sai tiền tố `JT`, có ký tự không phải chữ số: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`.
- **Trường hợp tính chữ số kiểm tra:** nhập đúng 9 chữ số ASCII. Chương trình in `Mã đầy đủ: JT<10 chữ số>`. Nếu thiếu/thừa hoặc có ký tự khác số: `Lỗi: Cần đúng 9 chữ số`.
- **Menu phụ nhập lựa chọn khác 1, 2:** `Lựa chọn không hợp lệ.`
- **Chuỗi rỗng:** `clean("")` trả về `""`; khi kiểm tra mã thì báo sai dạng.

### Chức năng 2 – Nhận đơn

- **Input:** mã vận đơn và tên người nhận.
- **Output thành công:** thêm `[mã đã chuẩn hóa, tên đã bỏ khoảng trắng hai đầu]` vào danh sách và in `Đã nhận <mã> cho <người nhận>. Có <số đơn> đơn.`
- **Các trường hợp lỗi:**
  - Sai dạng mã: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`.
  - Đúng dạng nhưng sai Luhn: `Lỗi: Mã vận đơn sai chữ số kiểm tra`.
  - Mã đã có trong danh sách: `Lỗi: Mã <MÃ> đã được nhận`.
  - Tên rỗng hoặc chỉ có dấu cách: `Lỗi: Người nhận không được để trống`.
- Khi lỗi, danh sách đơn không thay đổi.

### Chức năng 3 – Kiểm tra lô mã đối tác

- **Input:** các mã cách nhau bằng dấu phẩy.
- **Output:** `Hợp lệ <a>/<n> mã.`; nếu có mã sai thì in thêm `Mã sai: ...`, các mã sai giữ nguyên thứ tự và chỉ bỏ khoảng trắng hai đầu.
- Mã sai gồm cả mã sai định dạng và mã sai chữ số kiểm tra.
- Lô rỗng: `Hợp lệ 0/0 mã.` và không in dòng `Mã sai`.
- Lô toàn mã hợp lệ: không in dòng `Mã sai`.

### Chức năng 4 – Xem đơn đã nhận

- **Input:** chọn `4`.
- **Output:** in lần lượt số thứ tự, mã vận đơn và người nhận của tất cả đơn hiện có, gồm 3 đơn mẫu và các đơn nhận thêm.

### Chức năng 5 – Thoát

- **Input:** chọn `5`.
- **Output:** `Đã đóng ca nhận hàng. Tạm biệt!` và kết thúc chương trình.

### Menu chính

- Chấp nhận các lựa chọn từ `1` đến `5`.
- Nếu nhập giá trị khác, kể cả chữ hoặc chuỗi rỗng: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Sau đó menu được hiển thị lại.

## 2. Luồng chương trình

1. Tạo danh sách đơn ban đầu bằng `make_parcels()`.
2. Hiển thị menu chính và đọc lựa chọn.
3. Nếu chọn `1`, hiển thị menu phụ để kiểm tra mã hoặc tính chữ số kiểm tra.
4. Nếu chọn `2`, đọc mã và người nhận, gọi `receive`; bắt lỗi `ValueError` để chương trình tiếp tục.
5. Nếu chọn `3`, tách chuỗi theo dấu phẩy, gọi `invalid_codes`, tính số mã hợp lệ và in danh sách mã sai nếu có.
6. Nếu chọn `4`, duyệt và in danh sách đơn đã nhận.
7. Nếu chọn `5`, in thông báo đóng ca và thoát vòng lặp.
8. Nếu lựa chọn không hợp lệ, in thông báo lỗi và quay lại menu chính.

## 3. Giải thích các hàm đệ quy

### `clean(text)`

- **Trường hợp cơ sở:** `text == ""`, trả về chuỗi rỗng. Không còn ký tự để xử lý nên đệ quy dừng.
- **Bước đệ quy:** lấy ký tự đầu. Nếu là dấu cách hoặc `-` thì bỏ qua; nếu không thì đổi sang chữ hoa và ghép với kết quả `clean(text[1:])`.
- Mỗi lần gọi xử lý một ký tự, chuỗi truyền vào ngắn hơn một ký tự nên cuối cùng sẽ về chuỗi rỗng.
- Không sử dụng `replace()` và không dùng vòng lặp.

### `luhn_sum(digits, double)`

- **Trường hợp cơ sở:** `digits == ""`, trả về `0`.
- **Bước đệ quy:** lấy chữ số cuối. Nếu `double` là `True` thì nhân đôi; nếu kết quả lớn hơn 9 thì trừ 9. Cộng giá trị đó với lời gọi cho phần chuỗi còn lại và đảo trạng thái `double`.
- Mỗi lần gọi bỏ đi một chữ số ở cuối, vì vậy chuỗi sẽ ngắn dần đến rỗng.

#### Chạy tay `luhn_sum("8402193752", False)`

Đọc từ phải sang trái. `False` nghĩa là chữ số cuối cùng không nhân đôi.

| Tầng | Chữ số | Có nhân đôi? | Giá trị cộng |
|---:|---:|---|---:|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có: 5 × 2 | 1 (10 - 9) |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có: 3 × 2 | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có: 1 × 2 | 2 |
| 7 | 2 | Không | 2 |
| 8 | 0 | Có: 0 × 2 | 0 |
| 9 | 4 | Không | 4 |
| 10 | 8 | Có: 8 × 2 = 16 | 7 (16 - 9) |
| 11 | Chuỗi rỗng | Không còn chữ số | 0 (dừng) |

Tổng: `2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40`. Vì `40 % 10 == 0`, mã `JT8402193752` hợp lệ.

### `invalid_codes(codes)`

- **Trường hợp cơ sở:** danh sách rỗng `[]`, trả về `[]` vì không còn mã để kiểm tra.
- **Bước đệ quy:** lấy mã đầu tiên, bỏ khoảng trắng hai đầu, chuẩn hóa và kiểm tra Luhn. Gọi đệ quy với `codes[1:]` để xử lý phần còn lại. Nếu mã đầu sai thì ghép nó vào đầu kết quả; nếu đúng thì chỉ trả về kết quả phần còn lại.
- Mỗi lần gọi loại bỏ một phần tử đầu danh sách, nên danh sách cuối cùng trở thành rỗng và hàm dừng.
- Kết quả giữ nguyên thứ tự các mã sai.

## 4. Độ phức tạp khi dùng `text[1:]` trong `clean`

Với chuỗi có `n` ký tự, các lần cắt tạo ra chuỗi có độ dài lần lượt `n-1`, `n-2`, ..., `1`, `0`. Tổng số ký tự cần chép là:

`(n - 1) + (n - 2) + ... + 1 + 0 = n(n - 1) / 2`.

Do đó thời gian và tổng lượng ký tự phải sao chép là **O(n²)**. Độ sâu ngăn xếp đệ quy là **O(n)**.

## 5. Các điểm kiểm tra dữ liệu

- Mã được chuẩn hóa trước khi kiểm tra chữ số Luhn.
- Phần số phải có đúng 10 ký tự và là chữ số ASCII.
- Hàm `receive` kiểm tra định dạng, chữ số kiểm tra, mã trùng và tên người nhận trước khi thêm đơn.
- Các hàm nghiệp vụ không gọi `input()` hoặc `print()`.
- `clean`, `luhn_sum` và `invalid_codes` dùng đệ quy, không dùng vòng lặp.
