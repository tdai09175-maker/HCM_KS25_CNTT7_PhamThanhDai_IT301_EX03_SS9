# Phân tích và thiết kế

## 1. Input / Output và luồng chức năng

| Chức năng | Input | Trường hợp thường | Trường hợp bẫy |
|---|---|---|---|
| Xem toàn bộ | Không có | In `A -> B -> None` và `Tổng: n khách` | Danh sách rỗng in `None` và tổng 0 |
| Xem trang | Vị trí bắt đầu 1..n | In tối đa 3 khách theo định dạng `vị trí. mã` | Không phải số hoặc ngoài khoảng; in `Lỗi: ...` |
| Đặt cọc | Mã khách | Thêm cuối, in mã và vị trí mới | Mã sai hoặc trùng; không thay đổi danh sách |
| Chèn ưu tiên | Mã và vị trí 1..n+1 | Chèn đúng vị trí; in mã và vị trí | Kiểm tra mã trước, sau đó kiểm tra vị trí |
| Hủy suất | Vị trí 1..n | Xóa node, cập nhật `head`/`tail`; in mã và vị trí | Danh sách rỗng hoặc vị trí sai |
| Thoát | Chọn 5 | In lời tạm biệt và kết thúc vòng lặp | Chọn menu khác ngoài 1..5 thì in thông báo lỗi |

Luồng chính:

```text
Khởi tạo danh sách mẫu
  -> In menu
  -> Đọc lựa chọn
  -> Gọi chức năng tương ứng
  -> Bắt lỗi dữ liệu và in "Lỗi: <thông báo>"
  -> Quay lại menu
  -> Chọn 5 thì thoát
```

## 2. Thiết kế danh sách liên kết đơn

Mỗi node có `value` và `next`. `head` trỏ khách đầu tiên, `tail` trỏ khách cuối.

### Chèn ở đầu (index 0)

```text
Trước: head -> A -> B -> tail C
Sau tạo X:
head -> X -> A -> B -> tail C

X.next = A
head = X
```

Nếu danh sách rỗng, `X` vừa là `head` vừa là `tail`.

### Chèn ở giữa (index k)

```text
Tìm node đứng trước index k:
A -> B -> C -> D

X.next = C
B.next = X

Kết quả: A -> B -> X -> C -> D
```

### Chèn sau tail (index n)

```text
tail.next = X
tail = X

Kết quả: A -> B -> C -> X
```

### Hủy node cuối (index n-1)

```text
Tìm node đứng trước tail:
A -> B -> C
B.next = C.next  // C.next là None
tail = B

Kết quả: A -> B -> tail
```

Nếu hủy node duy nhất: `head = None`, `tail = None`.

## 3. Duyệt và Big-O

| Phương thức | Số node phải đi qua | Big-O |
|---|---:|---:|
| `count()` | n | O(n) |
| `get(index)` | index+1 | O(n) |
| `insert_at(index, value)` | Tối đa index-1 để tìm node trước | O(n) |
| `remove_at(index)` | Tối đa index | O(n) |
| `page(start_text)` | start-1 + tối đa 3 node | O(n) |
| `add_last(value)` | 0 nhờ `tail` | O(1) |

So với Python list: chèn hoặc xóa ở đầu danh sách liên kết đều chỉ đổi vài con trỏ O(1), trong khi list Python phải dịch các phần tử còn lại O(n). Truy cập theo chỉ số của linked list tốn O(n), còn Python list truy cập O(1).
