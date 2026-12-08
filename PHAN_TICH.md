Phân tích và thiết kế: đặt cọc CellphoneS
1. Input / Output
Chức năng	Dữ liệu nhập (kiểu)	Kết quả in ra khi hợp lệ	Thông báo trong các bẫy
Xem toàn bộ danh sách	Không có	In toàn bộ danh sách khách đặt cọc và tổng số khách	Danh sách rỗng nếu chưa có khách
Khách đặt cọc (thêm cuối)	Mã khách (str)	Thêm khách mới vào cuối danh sách, thông báo vị trí khách	Mã khách không được để trống
Chèn khách ưu tiên	Vị trí (int), mã khách (str)	Chèn khách vào vị trí được chọn trong danh sách	Vị trí âm, vượt quá số node, nhập sai kiểu dữ liệu
Hủy suất theo vị trí	Vị trí cần hủy (int)	Xóa khách tại vị trí chỉ định và cập nhật lại danh sách	Danh sách rỗng, vị trí không tồn tại
Xem một trang khách	Vị trí bắt đầu (int)	Hiển thị tối đa số khách trong một trang từ vị trí bắt đầu	Vị trí không hợp lệ, nhập không phải số
2. Luồng chương trình
Bắt đầu chương trình
        |
        v
Khởi tạo Linked List
        |
        v
Hiển thị menu
        |
        v
Người dùng chọn chức năng
        |
        +----------------+
        |                |
        v                v
      Case 1           Case 2
   Xem danh sách    Thêm khách
        |                |
        v                v
   Duyệt Linked     add_last()
   List lấy dữ liệu     |
        |                |
        +----------------+
        |
        v
      Case 3
 Chèn khách ưu tiên
        |
        v
    insert_at()
        |
        v
 Tìm node trước vị trí
        |
        v
 Nối node mới vào danh sách

        |
        v
      Case 4
  Hủy suất theo vị trí
        |
        v
    cancel_at()
        |
        v
 Tìm node cần xóa
        |
        v
 Cập nhật liên kết next

        |
        v
      Case 5
       Thoát
3. Sơ đồ con trỏ khi chèn, hủy
a. Chèn node (insert_at)
Danh sách ban đầu:
head
 |
 v
A  →  B  →  C  →  D
Chèn X vào vị trí trước C:
insert_at(2, "X")
Bước 1: Tạo node mới
new_node

   X → None
Bước 2: Cho node mới nối tới node phía sau
B        C

X ─────→ C
Tương đương:
new_node.next = current.next
Bước 3: Node trước nối tới node mới
A → B → X → C → D
Tương đương:
current.next = new_node
b. Hủy node (cancel_at)
Danh sách:
A → B → C → D
Xóa C.

Tìm node trước C:
current
  |
  v
A → B → C → D
Cho B bỏ qua C:
current.next = current.next.next
Kết quả:
A → B → D
Node C bị tách khỏi danh sách.
4. Số node đi qua và Big-O
Phương thức	Số node đi qua (vị trí k)	Big-O
Duyệt toàn bộ danh sách	n node	O(n)
Thêm cuối (add_last) có tail	0 node (truy cập trực tiếp tail)	O(1)
Chèn vị trí k (insert_at)	Đi qua k node để tìm vị trí	O(k), trường hợp xấu nhất O(n)
Hủy vị trí k (cancel_at)	Đi qua k node để tìm node trước node cần xóa	O(k), trường hợp xấu nhất O(n)
Lấy trang (page)	Đi tới vị trí bắt đầu + số node cần lấy	O(k + m)
Trong đó:
- n: tổng số node trong danh sách
- k: vị trí cần thao tác
- m: số lượng phần tử cần hiển thị
5. So với list Python
Thao tác	Linked List	Python list
Thêm cuối	O(1) nếu có tail	O(1) trung bình
Chèn đầu	O(1)	O(n) vì phải dịch phần tử
Chèn giữa	O(k) vì phải đi tới vị trí	O(n) vì phải dịch phần tử phía sau
Xóa giữa	O(k) vì chỉ đổi liên kết	O(n) vì phải dồn phần tử
Truy cập phần tử theo vị trí	O(n) vì phải duyệt từng node	O(1) vì có index
Bộ nhớ	Mỗi node chứa thêm con trỏ next	Lưu liên tục trong bộ nhớ
Nhận xét:
Linked List phù hợp với các bài toán thường xuyên thêm, xóa node vì chỉ cần thay đổi liên kết giữa các node.

Python list phù hợp với việc truy cập nhanh theo vị trí vì có thể lấy trực tiếp bằng index.

Trong bài toán đặt cọc CellphoneS, Linked List phù hợp vì khách có thể:
- thêm khách mới vào cuối,
- chèn khách ưu tiên,
- hủy suất bất kỳ vị trí nào.
Các thao tác này chủ yếu cần thay đổi liên kết node thay vì dịch chuyển toàn bộ dữ liệu như Python list.