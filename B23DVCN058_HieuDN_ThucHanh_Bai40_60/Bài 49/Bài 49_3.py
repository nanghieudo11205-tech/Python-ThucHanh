'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập thông tin khách hàng và lưu vào Dictionary với cấu trúc {Key: Tên, Value: Tuổi}.
'''

# === PHẦN 1: Nhập từ bàn phím số lượng khách hàng n (n >= 1) ===

while True:
    n = int(input("Number of customers: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập số lượng khách hàng n >= 1.")

# === PHẦN 3: Khởi tạo Dictionary để lưu thông tin khách hàng ===
# Khởi tạo một Dictionary rỗng với cấu trúc mong muốn:
# - Key (Khóa): Tên khách hàng (str)
# - Value (Giá trị): Tuổi khách hàng (int)
customers = {}

# === PHẦN 2: Nhập thông tin từng khách hàng và lưu vào Dictionary ===

for i in range(n):
    name = input("Customer name: ")
    age = int(input("Customer age: "))
    # Gán cặp Key-Value vào Dictionary: tên làm khóa, tuổi làm giá trị
    customers[name] = age

# Hiển thị toàn bộ Dictionary khách hàng đã lưu
print("Dictionary khách hàng:")
print(customers)
