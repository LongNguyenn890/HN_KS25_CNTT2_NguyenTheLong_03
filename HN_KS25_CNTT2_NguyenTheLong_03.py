customers_list = [
    {
        'id': 'KH001',
        'name': 'Tran Minh Cuong',
        'phone_number': '0987654321',
        'total_acc_price': 12500000,
        'count_buy': 5,
        'chiet_khau': 5,
        'rank': "Vàng"
    }
]

def display_customer_list(customer_list):

    if len(customer_list) == 0:
        print('Danh sách khách hàng hiện đang rỗng')
        return
    
    print('--- DANH SÁCH KHÁCH HÀNG ---')

    for index, customer in enumerate(customer_list,start=1):

        print(f'{index}. Mã khách hàng: {customer['id']:<10} | Họ tên: {customer['name']:<20} | SĐT: {customer['phone_number']:<10} | Tổng chi tiêu: {customer['total_acc_price']} {'VND':<13} | Số lần mua hàng: {customer['count_buy']:<10} | Chiết khấu ưu đãi: {customer['chiet_khau']}{'%':<5} | Hạng: {customer['rank']}')


def filter_rank(total_acc_price):

    if total_acc_price >= 30_000_000:
        return 10, 'Kim cương'
    elif total_acc_price >= 15_000_000:
        return 5, 'Vàng'
    elif total_acc_price >= 5_000_000:
        return 2, 'Bạc'
    else:
        return 0, "Đồng"
    
def find_customer_by_id(id, customer_list):

    for customer in customer_list:
        if customer['id'] == id:
            return customer
    return None

def find_customer_by_keyword(keyword, customer_list):

    list_customer = []
    for customer in customer_list:
        if keyword in customer['name'].lower():
            list_customer.append(customer)

    return list_customer

    
def add_new_customer(customer_list):

    while True:

        new_id = input('Nhập mã khách hàng: ').strip().upper()

        if not new_id:
            print('Không được để trống. Vui lòng nhập lại !')
            continue

        found = find_customer_by_id(new_id, customer_list)

        if found:
            print('Mã khách hàng không được trùng. Vui lòng nhập lại !')
            continue

        break

    while True:

        name = input('Nhập tên khách hàng: ').strip().title()

        if not name:
            print('Tên không được để trống. Vui lòng nhập lại !')
            continue

        break

    while True:

        phone_number = input('Nhập số điện thoại: ').strip()

        if not phone_number:
            print('Số điện thoại không được để trống. Vui lòng nhập lại !')
            continue

        if not phone_number.isdigit():
            print('Không được chứa chữ cái. Vui lòng nhập lại !')
            continue

        break

    while True:

        try:

            total_acc_price = int(input('Nhập tổng chi ban đầu: '))

            if total_acc_price < 0:
                print('Tổng chi phải lớn hơn hoặc bằng 0')
                continue
            break

        except ValueError:
            print('Tổng chi phải là số. Vui lòng nhập lại !')

    while True:

        try:

            count_by = int(input('Nhập số lần mua ban đầu: '))

            if count_by < 0:
                print('Số lần mua ban đầu phải lớn hơn hoặc bằng 0')
                continue
            break
        except ValueError:
            print('Số lần mua phải là số. Vui lòng nhập lại')


    chiet_khau, rank = filter_rank(total_acc_price)

    customer_list.append({
        'id': new_id,
        'name': name,
        'phone_number': phone_number,
        'total_acc_price': total_acc_price,
        'count_buy': count_by,
        'chiet_khau': chiet_khau,
        'rank': rank
    })

    print('Thêm mới thành công !')


def update_infor_customer(customer_list):

    while True:

        id = input('Nhập mã khách hàng cần cập nhật: ').strip().upper()

        if not id:
            print('Không được để trống. Vui lòng nhập lại !')
            continue

        found = find_customer_by_id(id, customer_list)

        if not found:
            print('Không tìm thấy mã khách hàng. Vui lòng nhập lại !')
            continue

        break


    while True:

        new_phone_number = input('Nhập số điện thoại mới: ').strip()

        if not new_phone_number:
            print('Số điện thoại không được để trống. Vui lòng nhập lại !')
            continue

        if not new_phone_number.isdigit():
            print('Không được chứa chữ cái. Vui lòng nhập lại !')
            continue

        break

    while True:

        try:

            new_total_acc_price = int(input('Nhập tổng chi mới: '))

            if new_total_acc_price < 0:
                print('Tổng chi phải lớn hơn hoặc bằng 0')
                continue
            break

        except ValueError:
            print('Tổng chi phải là số. Vui lòng nhập lại !')

    while True:

        try:

            new_count_buy = int(input('Nhập số lần mua mới: '))

            if new_count_buy < 0:
                print('Số lần mua ban lớn hơn hoặc bằng 0')
                continue
            break
        except ValueError:
            print('Số lần mua phải là số. Vui lòng nhập lại')

    
    found['phone_number'] = new_phone_number
    found['total_acc_price'] = new_total_acc_price
    found['count_buy'] = new_count_buy
    found['chiet_khau'], found['rank'] = filter_rank(new_total_acc_price)

    print('Cập nhật thành công !')

def remove_customer(customer_list):

    while True:

        id = input('Nhập mã khách hàng cần xóa: ').strip().upper()

        if not id:
            print('Không được để trống. Vui lòng nhập lại !')
            continue

        found = find_customer_by_id(id, customer_list)

        if not found:
            print('Không tìm thấy mã khách hàng. Vui lòng nhập lại !')
            continue

        break

    confirm = input('Bạn có chắc muốn xóa khách hàng này khỏi hệ thống không? (Y/N): ').strip().upper()

    if confirm == 'Y':
        customer_list.remove(found)
        print(f'Đã xóa thành công khách hàng {id}')
    else:
        print('Bạn đã hủy thao tác !')

def search_customer(customer_list):

    while True:
        print('--- LỰA CHỌN TÌM KIẾM ---')
        print('1. Tìm kiếm theo Mã khách hàng')
        print('2. Tìm kiếm theo tên')
        print('3. Thoát chức năng')

        try:
            choice = int(input('Nhập lựa chọn của bạn: '))
        except ValueError:
            print('Không được nhập chữ. Vui lòng nhập lại')
            continue

        match choice:

            case 1:

                id = input('Nhập mã khách hàng cần tìm: ').strip().upper()

                if not id:
                    print('Không được để trống')
                    continue

                customer = find_customer_by_id(id, customer_list)

                if not customer:
                    print('Không tìm thấy mã khách hàng')
                    continue
                
                print('--- THÔNG TIN KHÁCH HÀNG ---')
                print(f'Mã khách hàng: {customer['id']:<10} | Họ tên: {customer['name']:<20} | SĐT: {customer['phone_number']:<10} | Tổng chi tiêu: {customer['total_acc_price']} {'VND':<13} | Số lần mua hàng: {customer['count_buy']:<10} | Chiết khấu ưu đãi: {customer['chiet_khau']}{'%':<5} | Hạng: {customer['rank']}')

            case 2:

                keyword = input('Nhập tên khách hàng cần tìm: ').strip().lower()

                list_customer_found = find_customer_by_keyword(keyword, customer_list)

                if not list_customer_found:
                    print('Không tìm thấy khách hàng')
                    continue

                print('--- THÔNG TIN KHÁCH HÀNG ---')

                for customer in list_customer_found:
                    print(f'Mã khách hàng: {customer['id']:<10} | Họ tên: {customer['name']:<20} | SĐT: {customer['phone_number']:<10} | Tổng chi tiêu: {customer['total_acc_price']} {'VND':<13} | Số lần mua hàng: {customer['count_buy']:<10} | Chiết khấu ưu đãi: {customer['chiet_khau']}{'%':<5} | Hạng: {customer['rank']}')
                
            case 3:
                print('Thoát chức năng...')
                break
            case _:
                print('Lựa chọn không hợp lệ. Vui lòng nhập lại !')

def thong_ke_phan_hang(customer_list):

    diamon = 0
    gold = 0
    silver = 0
    copper = 0

    for c in customer_list:

        if c['rank'] == 'Kim cương':
            diamon += 1
        elif c['rank'] == 'Vàng':
            gold += 1
        elif c['rank'] == 'Bạc':
            silver += 1
        else:
            copper += 1

    print('--- THỐNG KÊ ---')
    print(f'1. Kim cương: {diamon}')
    print(f'2. Vàng: {gold}')
    print(f'3. Bạc: {silver}')
    print(f'4. Đồng: {copper}')


def main():

    while True:

        print('--- QUẢN LÝ KHÁCH HÀNG ---')
        print('1. Hiển thị danh sách khách hàng')
        print('2. Đăng kí khách hàng mới')
        print('3. Cập nhật thông tin giao dịch')
        print('4. Xóa dữ liệu khách hàng')
        print('5. Tìm kiếm khách hàng')
        print('6. Thống kê phân hạng thành viên')
        print('7. Thoát')
        print('----------------------------')

        try:
            choice = int(input('Nhập lựa chọn (1 - 7): '))
        except ValueError:
            print('Không được nhập chữ. Vui lòng nhập lại')
            continue

        match choice:

            case 1:
                display_customer_list(customers_list)

            case 2:
                add_new_customer(customers_list)

            case 3:
                update_infor_customer(customers_list)

            case 4:
                remove_customer(customers_list)

            case 5:
                search_customer(customers_list)

            case 6:
                thong_ke_phan_hang(customers_list)

            case 7:
                print('Thoát chương trình...')
                break
            case _:
                print('Lựa chọn không hợp lệ. Vui lòng nhập lại')
main()