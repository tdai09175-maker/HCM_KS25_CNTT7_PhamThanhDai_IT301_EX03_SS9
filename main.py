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

def add(customer):
    code = input('Mã khách:').strip().upper()
    customer.add_last(code)
    print(f'Đã nhận cọc của {code},vị trí:{customer.count()}')

def insert(customer):

    try:
        index = int(input('nhập vị trí:'))
    except ValueError:
        print('Hãy nhập đúng định dạng.')
    
    value = input('Nhập giá trị:').strip().upper()
    customer.insert_at(index,value)
    print(f"Đã chèn khách {value} vào vị trí {index}")

def remove(customer):
    try:
        position = int(input('Nhập vị trí muốn xóa:'))
    except ValueError:
        print('Nhập đúng định dạng !')
    
    cancel_at(customer,position)
    print('Đã xóa thành công')

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customer = make_list()
    while True:
        show_menu()
        choice = input('Hãy nhập chức năng:')

        match choice:
            
            case '1':
                print('1.Xem toàn bộ / 2.Một trang 3 khách')
                choose = input('Hãy nhập chức năng:')
                if choose == '1':
                    print(customer.to_text())
                    print(f'Tổng số: {customer.count()}')
                elif choose == '2':
                    try:
                        index = int(input('Từ vị trí:'))
                        result = page(customer,index)
                        for i in range(len(result)):
                            print(f'{result[i][0]}.{result[i][1]}')
                    except ValueError:
                        print('Hãy nhập đúng index')
                else:
                    print('Vui lòng nhập lại')
            
            case '2':
                add(customer)
            
            case '3':
                insert(customer)
            
            case '4':
                remove(customer)
            
            case '5':
                print('Thoát chương trình')
                break

            case _:
                print('Vui lòng nhập lại')
                    


if __name__ == "__main__":
    main()
