'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập thông tin sản phẩm và lưu vào Dictionary với cấu trúc {Key: Tên sản phẩm, Value: Giá bán}.
'''

# === PHẦN 1: Nhập số lượng sản phẩm n ===

while True:
    n = int(input("Number of products: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# === PHẦN 3: Khởi tạo Dictionary lưu sản phẩm ===
# Cấu trúc Dictionary:
# - Key (Khóa): Tên sản phẩm (chuỗi str)
# - Value (Giá trị): Giá bán (số nguyên int)
products = {}

# === PHẦN 2: Nhập thông tin và lưu vào Dictionary ===

for i in range(n):
    name = input("Product name: ")
    price = int(input("Price: "))
    # Lưu vào Dictionary: gán tên làm khóa, giá làm giá trị
    products[name] = price

# In toàn bộ cấu trúc Dictionary sản phẩm đã lưu
print("Dictionary sản phẩm:")
print(products)
