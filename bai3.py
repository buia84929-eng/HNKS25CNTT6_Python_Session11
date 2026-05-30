product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {

        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy cong sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print('''
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
''')
    choice = int(input("Vui lòng chọn chức năng (1-5): "))
    match choice :
        case 1:
            if not product_list:
                print("Danh sách sản phẩm hiện tại đang trống")
                continue
            print('Danh sách sản phẩm hiện tại:')
            for index, value in enumerate(product_list, start=1):
                print(f"{index}. Mã SP: {value['product_id']} | Tên : {value['product_name']} | Giá: {value['price']} | Số lượng: {value['quantity']}")
        
        case 2:
            new_id = input("- Nhập mã sản phẩm: ").strip().upper()
            new_name = input("- Nhập tên sản phẩm: ").strip()
            new_price = float(input("- Nhập giá sản phẩm: ")).strip()
            new_quantity = int(input("- Nhập số lượng sản phẩm: ")).strip()

            for index, value in enumerate(product_list):
                if value["product_id"] == new_id:
                    print("Mã sản phẩm đã tồn tại, vui lòng nhập mã khác")
                    break
            else:
                if new_price <= 0 or new_quantity <= 0:
                    print("Giá và số lượng phải là số nguyên dương, vui lòng nhập lại")
                    break

                new_product = {
                    "product_id": new_id,
                    "product_name": new_name,
                    "price": new_price,
                    "quantity": new_quantity
                }
                product_list.append(new_product)
                print("Thêm sản phẩm thành công")
        
        case 3:
            update_id = input("- Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            for index, value in enumerate(product_list):
                if value["product_id"] == update_id:
                    new_name = input("- Nhập tên sản phẩm mới: ").strip()
                    new_price = float(input("- Nhập giá sản phẩm mới: ")).strip()
                    new_quantity = int(input("- Nhập số lượng sản phẩm mới: ")).strip()

                    if new_price <= 0 or new_quantity <= 0:
                        print("Giá và số lượng phải là số nguyên dương, vui lòng nhập lại")
                        break

                    product_list[index]["product_name"] = new_name
                    product_list[index]["price"] = new_price
                    product_list[index]["quantity"] = new_quantity
                    print("Cập nhật sản phẩm thành công")
                    break
            else:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
        
        case 4:
            delete_id = input("- Nhập mã sản phẩm cần xóa: ").strip().upper()
            for index, value in enumerate(product_list):
                if value["product_id"] == delete_id:
                    del product_list[index]
                    print("Xóa sản phẩm thành công")
                    break
            else:
                print("Không tìm thấy mã sản phẩm cần xóa!")
        
        case 5:
            print("Thoát chương trình. Hẹn gặp lại!")
            break
        
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại!")

# input/ output : input là các thông tin về sản phẩm, output là các thông báo về việc hiển thị, thêm, cập nhật, xóa sản phẩm hoặc thoát chương trình.
# giải pháp : sử dụng vòng lặp while để tạo menu chức năng, sử dụng match case để xử lý các lựa chọn của người dùng, sử dụng list để lưu trữ thông tin 
# sản phẩm và các thao tác thêm, cập nhật, xóa sản phẩm trong list.
# thuật toán :
# 1. Hiển thị menu chức năng
# 2. Nhận lựa chọn của người dùng
# 3. Xử lý lựa chọn bằng match case
# 4. Thực hiện các thao tác tương ứng với lựa chọn của người dùng
