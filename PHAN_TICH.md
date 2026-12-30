# Phân tích Ahamove Batch Import CLI

## Chức năng

### 1. Xem các mã đã nhập
- Input: chọn `1`.
- Output: mỗi mã theo thứ tự, ví dụ `1. AH000101`; cuối cùng `Có 5 mã`.
- Vị trí tính từ 1.

### 2. Kiểm tra lô
- Input: chọn `2`, rồi nhập các mã cách nhau bằng dấu phẩy.
- Chuỗi được bỏ khoảng trắng và viết hoa trước khi kiểm tra.
- Không trùng: `Lô <n> mã: không có mã lặp`.
- Có trùng: `Lô <n> mã: mã thứ <j> lặp lại mã thứ <i> (<mã>)`.
- Lần trùng trả về là lần gặp trùng đầu tiên.
- Ví dụ `AH000201, AH000202, AH000203, AH000202, AH000201` báo mã thứ 4 lặp mã thứ 2.

### 3. Nhập lô
- Input: chọn `3`, rồi nhập chuỗi mã.
- Mã đã có hoặc đã gặp trước trong lô bị bỏ.
- Mã mới được thêm vào cuối `stock`.
- Output: `Đã nhập <a> mã, bỏ <b> mã trùng`.
- Nếu có mã bị bỏ: `Mã bị bỏ: <các mã, cách nhau bởi dấu phẩy và dấu cách>`.
- Danh sách bị bỏ giữ đúng thứ tự gặp.

### 4. Tra một mã
- Input: chọn `4`, rồi nhập mã cần tra.
- Mã hợp lệ và tồn tại: `Mã <mã> ở vị trí <i>`.
- Không tồn tại: `Chưa có mã <mã>`.
- Mã sai định dạng: `Lỗi: Mã đơn không hợp lệ: <chuỗi đã nhập>`.

### 5. Thoát
- Input: chọn `5`.
- Output: `Hệ thống có <n> mã. Tạm biệt!`.

Chọn menu sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và tiếp tục vòng lặp.

## Bẫy dữ liệu

### Viết khác kiểu
` ah000201 ` và `AH000201` đều chuẩn hóa thành `AH000201`.

### Lần lặp đầu tiên
Với `201, 202, 203, 202, 201`, mã thứ 4 là lần trùng đầu tiên và lặp mã thứ 2.

### Trùng trong lô và trùng với hệ thống
Khi nhập `201, 105, 202, 201, 202` với `105` đã có:
- `201` được thêm.
- `105` bị bỏ vì đã có trong hệ thống.
- `202` được thêm.
- `201` và `202` gặp lại lần sau thì bị bỏ.

### Lô sai
- Chuỗi rỗng hoặc chỉ có dấu phẩy/dấu cách: `Lỗi: Lô không có mã nào`.
- Có mã sai định dạng: `Lỗi: Mã đơn không hợp lệ: <chuỗi đã nhập>`.
- Lô sai không được nhập một phần.

### Lô lớn
Kiểm tra lô và nhập lô duyệt từng mã một lượt. Tra mã dùng từ điển thay vì duyệt list.

## Luồng chương trình

1. Tạo `stock = make_stock()`.
2. Tạo `known = set(stock)` và `positions = {mã: vị trí}`.
3. In menu và đọc lựa chọn.
4. Chức năng 2 tách lô bằng `parse_batch`, rồi gọi `first_duplicate`.
5. Chức năng 3 tách lô rồi gọi `import_batch`; cập nhật `known` trong hàm và cập nhật `positions` sau khi list thay đổi.
6. Chức năng 4 gọi `position_of`.
7. Chức năng 5 in số mã và thoát.

Mọi lỗi `ValueError` được bắt tại menu để chương trình không dừng.

## Các bước `first_duplicate`

**B1:** Tạo từ điển rỗng `first_positions` để lưu vị trí lần xuất hiện đầu của từng mã.

**B2:** Duyệt `codes` từ trái sang phải, vị trí bắt đầu từ 1.

**B3:** Nếu mã đã có trong từ điển, đây là lần trùng đầu gặp và trả `(vị trí đầu, vị trí hiện tại)`.

**B4:** Nếu mã chưa có, ghi mã và vị trí hiện tại vào từ điển.

**B5:** Duyệt hết mà không trùng thì trả `None`.

Bảng chạy tay `201, 202, 203, 202, 201`:

| Vị trí | Mã | Có trong `first_positions`? | Hành động |
|---:|---|---|---|
| 1 | AH000201 | Không | Lưu 201 -> 1 |
| 2 | AH000202 | Không | Lưu 202 -> 2 |
| 3 | AH000203 | Không | Lưu 203 -> 3 |
| 4 | AH000202 | Có | Trả `(2, 4)` |

Lưu đồ:

```text
Bắt đầu
  |
  v
Tạo first_positions rỗng
  |
  v
Đọc mã kế tiếp
  |
  v
Còn mã? --Không--> Trả None
  |
 Còn
  v
Mã đã lưu? --Có--> Trả (vị trí đầu, vị trí hiện tại)
  |
 Không
  v
Lưu mã -> vị trí
  |
  +----> Đọc mã kế tiếp
```

## Ba cấu trúc dữ liệu

- `stock` là list: giữ thứ tự mã và trả lời “danh sách gồm những mã nào”.
- `known` là tập hợp: kiểm tra nhanh mã đã có trong hệ thống hoặc đã gặp trong lô.
- `positions` là từ điển mã -> vị trí: trả vị trí khi tra một mã.

Khi nhập mã mới:
1. Thêm mã vào cuối `stock`.
2. Thêm mã vào `known`.
3. Cập nhật vị trí của mã trong `positions`.

Ba phần đều cần cập nhật để dữ liệu không lệch nhau.

## Độ phức tạp

Với lô 200.000 mã không lặp:

| Thao tác | Cách cũ | Cách mới |
|---|---|---|
| Kiểm tra lô | So từng mã với các mã đứng trước: khoảng `n(n-1)/2` phép so, O(n²) | Tập hợp/từ điển, tra trung bình O(1), tổng O(n) |
| Nhập lô | Kiểm tra trong list cho từng mã: O(n²) trong trường hợp tồi | Kiểm tra trong `known`: O(n) |
| Tra một mã | Duyệt list: O(n) | Lấy trong `positions`: O(1) trung bình |

Cho 200.000 mã không lặp, cách cũ có khoảng `19.999.900.000` cặp mã so tối đa trong một phép tìm trùng ngây; cách mới duyệt khoảng 200.000 mã và tra bảng băm theo trung bình hằng số.
