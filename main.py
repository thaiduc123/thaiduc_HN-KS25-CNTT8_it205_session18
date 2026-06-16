products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]

def show_products(product_list):
    if len(product_list) == 0:
        print("Cửa hàng hiện chưa có sản phẩm nào!")
    else: 
        print()
        print("-- Danh sách sản phẩm --")
        for value in product_list:
            print(f"ID: {value["id"]} | Tên sản phẩm: {value["name"]} | Giá bán: {value["price"]}")

def add_product(product_list):
    print("-- Thêm sản phẩm mới --")
    while True:
        id = input("Nhập vào ID sản phẩm: ").strip().upper()
        if id == "":
            print("ID không được để trống, vui lòng nhập lại")
            continue
        else:
            break
    while True:
        name = input("Nhập tên sản phẩm: ").strip()
        if name == "":
            print("Tên không để trống")
            continue
        else: 
            break
    while True:
        price = input("Nhập giá bán: ").strip()
        if not price.isnumeric():
            print("Giá phải nhập số")
            continue
        elif int(price) <=0:
            print("Giá bán phải lớn hơn 0")
            continue
        else:
            break
    new_product = {
        "id": id,
        "name": name,
        "price": price
    }
    product_list.append(new_product)
    print()
    print('Thêm sản phẩm thành công')
    
def update_price(product_list):
    print("-- Sửa sản phẩm mới --")
    while True:
        id = input("Nhập vào ID sản phẩm: ").strip().upper()
        if id == "":
            print("ID không được để trống, vui lòng nhập lại")
            continue
        else:
            break
    found = False
    for i in product_list:
        if i["id"] == id:
            found = True
            while True:
                price = input("Nhập giá mới: ")
                if not price.isnumeric():
                    print("Giá phải nhập số")
                    continue
                elif int(price) <=0:
                    print("Giá bán phải lớn hơn 0")
                    continue
                else:
                    break
            i["price"] = price
            break
    if found == False:
        print()
        print(f"Không tìm thấy sản phẩm có mã [{id}]")
    else: 
        print()
        print("Đã cập nhật giá thành công")
while True:
    print(
        """
            Quản lý cửa hàng
        1. xem danh sách sản phẩm
        2. Thêm sản phẩm mới
        3. cập nhật giá sản phẩm
        4. thoát
        """
    )
    choice = input("Nhập lựa chọn của bạn: ")
    if not choice.isdigit():
        print("Không hợp lệ, nhập lại")
        continue
    choice = int(choice)
    match choice:
        case 1:
            show_products(products)
        case 2: 
            add_product(products)
        case 3:
            update_price(products)
        case 4:
            print("Cảm ơn bạn đã sử dụng phần mềm!")
            print("[Chương trình kết thúc]")
            break
        case _:
            print("Lựa chọn không hợp lệ")