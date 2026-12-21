'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số lượng khách hàng n, nhập thông tin (tên, tuổi), lưu vào Dictionary và hiển thị danh sách khách hàng theo đúng thứ tự đã nhập.
'''

# === PHẦN 1: Nhập từ bàn phím số lượng khách hàng n (n >= 1) ===
print("Input:")
while True:
    n = int(input("Number of customers: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập số lượng khách hàng n >= 1.")

# === PHẦN 3: Khởi tạo Dictionary để lưu thông tin khách hàng ===
# - Key: Tên khách hàng (kiểu chuỗi str)
# - Value: Tuổi khách hàng (kiểu số nguyên int)
customers = {}

# === PHẦN 2: Nhập thông tin cho từng khách hàng ===
for i in range(n):
    name = input("Customer name: ")
    age = int(input("Customer age: "))
    # Lưu thông tin khách hàng vào Dictionary với Key là name, Value là age
    customers[name] = age

# === PHẦN 4: Hiển thị danh sách khách hàng theo đúng thứ tự đã nhập ===
print("Output:")
print("List Customers:")
# customers.items(): Trả về tập hợp các cặp (key, value) trong dictionary
# Từ Python 3.7+, Dictionary luôn bảo toàn thứ tự chèn (insertion order) của các phần tử
for name, age in customers.items():
    # In thông tin từng khách hàng đúng theo định dạng yêu cầu
    print(f"{name} : {age}")

