# Thong tin nhan vien ban đau
# employee = {
# "employee_id": "NV001",
# "full_name": "Nguyễn Văn An",
# "department": "Python Backend",
# "status": "probation"
# }

# # Lấy mã nhan viên
# employee_id = employee[0]

# # Lấy họ tên nhân viên
# full_name = employee["name"]

# # Cập nhật trạng thái nhân viên
# employee["employee_status"] = "official"

# # Thêm lương cơ bản
# employee.append("base_salary", 15000000)

# # Xóa phòng ban
# del employee["team"]

# print("Ma nhan vien:", employee_id)
# print("Họ ten nhan vien:", full_name)
# print("Thong tin nhan vien sau xử lý:", employee)

# Dictionary employee gồm các key : employee_id, full_name, department, status
# Vì employee là dictionary, không phải list hay tuple, nên không thể truy cập phần tử bằng index
# Vì employee là dictionary, nên có thể truy cập phần tử bằng key
# Muốn lấy mã nhân viên "NV001" cần viết lệnh employee["employee_id"]
# Vì key đúng là "full_name"
# Key đúng để lấy họ tên nhân viên là "full_name"
# Vì employee["employee_status"] = "official" thêm 1 key mới vào dict chứ k cập nhật
# Muốn cập nhật trạng thái nhân viên dùng key "status" 
# Vì dict k có append 
# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh employee["base_salary"] = 15000000
# Vì key "team" không tồn tại trong dictionary employee
# Muốn xóa thông tin phòng ban cần dùng key "department"

# Sửa code
employee = {
"employee_id": "NV001",
"full_name": "Nguyễn Văn An",
"department": "Python Backend",
"status": "probation"
}
employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]

print("- Mã nhân viên:", employee_id)
print("- Họ tên nhân viên:", full_name)
print("- Thông tin nhân viên sau xử lý:", employee)