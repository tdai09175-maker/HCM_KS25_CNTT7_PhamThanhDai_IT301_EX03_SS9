"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")

def add(customers):
    try:
        code = input("Mã khách: ").strip()
        code, position = deposit(customers, code)
        print("Đã nhận cọc của %s, vị trí %d." % (code, position))
    except (ValueError, IndexError) as error:
        print("Lỗi: %s" % error)

def insert(customers):
    code = input("Mã khách: ").strip()
    position_text = input("Vị trí: ").strip()
    try:
        code, position = prioritize(customers, code, position_text)
        print("Đã chèn %s vào vị trí %d." % (code, position))
    except (ValueError, IndexError) as error:
        print("Lỗi: %s" % error)

def remove(customers):
    position_text = input("Vị trí hủy: ").strip()
    try:
        code, position = cancel_at(customers, position_text)
        print("Đã hủy suất của %s (vị trí %d)." % (code, position))
    except (ValueError, IndexError) as error:
        print("Lỗi: %s" % error)

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                print("1. Toàn bộ  2. Một trang 3 khách")
                choose = input("Chọn cách xem: ").strip()
                if choose == "1":
                    print(customers.to_text())
                    print("Tổng: %d khách" % customers.count())
                elif choose == "2":
                    try:
                        start_text = input("Từ vị trí: ").strip()
                        for position, code in page(customers, start_text):
                            print("%d. %s" % (position, code))
                    except (ValueError, IndexError) as error:
                        print("Lỗi: %s" % error)
                else:
                    print("Lựa chọn không hợp lệ.")

            case "2":
                add(customers)

            case "3":
                insert(customers)

            case "4":
                remove(customers)

            case "5":
                print("Đã lưu danh sách đặt cọc. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
                    


if __name__ == "__main__":
    main()
