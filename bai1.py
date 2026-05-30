# # Thong tin sản phẩm ban đầu
# product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# # Lấy mã sản phẩm
# product_code = product_info[1]

# # Lấy tên sản phẩm
# product_name = product_info[2]

# # Đếm số lượng thông tin sản phẩm
# product_length = product_info.length()

# # Cập nhật giá bán
# product_info[3] = 279000

# print("Mã sản phẩm:", product_code)
# print("Tên sản phẩm:", product_name)
# print("Số lượng thong tin sản phẩm:", product_length)
# print("Thong tin sản phẩm sau cap nhat:", product_info)

# Tuple product_info ban đầu có 4 phần tử 
# Phần tử "SP001" nằm ở index 0
# Vì index 1 chứa áo polo nam, còn mã sản phẩm nằm ở index 0
# Phần tử "Áo polo nam" nằm ở index 1
# Vì index 2 chứa thông tin về size
# Vì tuple k có length 
# Muốn đếm số phần tử trong tuple, ta có thể dùng hàm len(product_info)
# Vì tuple không thể thay đổi
# Tuple không cho phép sửa trực tiếp phần tử 
# Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý bằng tạo 1 tuple mới 

# Sửa code
product_info = ("SP001", "Áo polo nam", "Size L", 299000)
product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)

# Tạo tuple mới với giá bán đã cập nhật
product_info = (product_info[0], product_info[1], product_info[2], 279000)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thong tin sản phẩm:", product_length)
print("Thong tin sản phẩm sau cap nhat:", product_info)

