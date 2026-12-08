# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| | | | |

## 2. Luồng chương trình

## 3. Thời gian

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | | | |
| Lấy hết n phần tử | | | |

Phiên bản Python, máy đo:

| n | pop(0) (ms) | remove_first (ms) |
|---|---|---|
| 10.000 | | |
| 20.000 | | |
| 40.000 | | |

## 4. Bộ nhớ

## 5. Kết luận
# Phân tích và thiết kế

## 1. Cấu trúc dữ liệu

Danh sách chờ là danh sách liên kết đơn `OrderLine` gồm `head`, `tail`, `size` và `issued`.
Mỗi lệnh được lưu trong `Node.value`, còn `Node.next` trỏ đến node kế tiếp.
Danh sách không dùng `list` Python để lưu dữ liệu nghiệp vụ.

## 2. Input/Output từng chức năng

### Chức năng 1 - Xem lệnh chờ

- Input: lựa chọn `1`.
- Thường: duyệt từ `head` đến `tail`, in mã lệnh, tài khoản nhận và số tiền; cuối cùng in tổng số lệnh và tổng tiền.
- Bẫy: danh sách rỗng thì chỉ in `Tổng: 0 lệnh, 0đ`.

### Chức năng 2 - Nhập lệnh

- Input: tài khoản nhận và số tiền.
- Thường: kiểm tra tài khoản gồm đúng 13 chữ số; kiểm tra số tiền là số nguyên trong khoảng từ 10.000 đến 500.000.000; thêm node ở tail và in kết quả.
- Bẫy: dữ liệu sai chỉ in `Lỗi: <thông báo>` và không cấp mã mới. Dữ liệu hợp lệ sau khi danh sách rỗng tiếp tục mã thứ tự kế tiếp theo `issued`.

### Chức năng 3 - Xử lý lệnh

- Input: chuỗi `k`.
- Thường: `k` phải là số nguyên dương; lấy tối đa `k` node ở head theo FIFO và in từng lệnh cùng số còn lại.
- Bẫy: `k` sai hoặc không dương báo `Số lệnh phải là số nguyên dương`. Nếu không còn lệnh báo `Không có lệnh chờ xử lý`. Khi `k` lớn hơn số lệnh thì xử lý hết.

### Chức năng 4 - Đo so sánh

- Input: lựa chọn `4`, không có dữ liệu nhập.
- Thường: dựng dữ liệu ngoài phần đo, đo lần lượt `pop(0)` và `remove_first` với `n = 10.000, 20.000, 40.000`, rồi in thời gian và bộ nhớ.
- Bẫy: mỗi lần đo đều dựng lại dữ liệu đầy đủ để so sánh công bằng.

### Chức năng 5 - Thoát

- Input: lựa chọn `5`.
- Output: in `Agribank cảm ơn quý khách!` và kết thúc vòng lặp.
- Bẫy: lựa chọn khác `1-5` in thông báo không hợp lệ và quay lại menu.

## 3. Luồng chương trình

1. Tạo danh sách mẫu bằng `make_line()`.
2. Hiện menu chính.
3. Đọc lựa chọn.
4. Gọi hàm tương ứng; bắt `ValueError` để in thông báo.
5. Với lựa chọn `5`, kết thúc; các lựa chọn khác hiển thị lại menu.

## 4. Độ phức tạp

| Thao tác | Độ phức tạp |
|---|---:|
| `pop(0)` một phần tử | O(n) do dịch toàn bộ phần còn lại |
| `remove_first` một phần tử | O(1) |
| `add_last` | O(1) |
| Lấy hết n phần tử bằng `pop(0)` | O(n²) |
| Lấy hết n phần tử bằng `remove_first` | O(n) |

Số đo thực tế trên máy kiểm tra (Python 3.14):

| n | pop(0) (ms) | remove_first (ms) |
|---:|---:|---:|
| 10000 | 100.5 | 1.7 |
| 20000 | 425.8 | 2.6 |
| 40000 | 1650.2 | 5.8 |

Khi n tăng gấp 2:

- `pop(0)`: 10.000 -> 20.000 tăng khoảng 4,24 lần; 20.000 -> 40.000 tăng khoảng 3,87 lần.
- `remove_first`: 10.000 -> 20.000 tăng khoảng 1,51 lần; 20.000 -> 40.000 tăng khoảng 2,22 lần.
- Kết quả phù hợp `pop(0)` là tăng nhanh bậc hai, còn danh sách liên kết tăng gần tuyến tính.

## 5. Bộ nhớ

Số byte đo bằng công thức trong `memory_per_item()` trên máy kiểm tra:

- Mỗi ô tham chiếu trong list: 8 byte.
- Mỗi node: 136 byte.

Node lớn hơn vì ngoài tham chiếu `value`, node còn có thuộc tính `next` và bộ nhớ cho `__dict__` của đối tượng. Giá trị lệnh không được tính vào công thức này.

Với 40.000 phần tử:

- List tham chiếu: 40.000 * 8 = 320.000 byte, khoảng 312,5 KiB.
- Node: 40.000 * 136 = 5.440.000 byte, khoảng 5.312,5 KiB.
- Chênh lệch khoảng 5.120.000 byte, tương đương 5.000 KiB.

Tuy danh sách liên kết tốn nhiều bộ nhớ hơn cho mỗi phần tử, thao tác lấy đầu là O(1), trong khi `pop(0)` là O(n). Với hàng chục nghìn lệnh cao điểm, node là lựa chọn phù hợp hơn để giảm thời gian xử lý FIFO cho Agribank; cần cân đối thêm bộ nhớ khi so với tốc độ.
