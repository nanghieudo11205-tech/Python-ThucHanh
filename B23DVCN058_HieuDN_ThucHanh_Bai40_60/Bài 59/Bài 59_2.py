'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số lượng sản phẩm n và nhập tên sản phẩm cùng giá bán tương ứng.
'''

# === PHẦN 1: Nhập số lượng sản phẩm n ===

while True:
    n = int(input("Number of products: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# === PHẦN 2: Nhập tên sản phẩm và giá bán tương ứng ===

# Lặp n lần để nhập thông tin cho n sản phẩm
for i in range(n):
    # Nhập tên sản phẩm (chuỗi str)
    name = input("Product name: ")
    # Nhập giá bán sản phẩm (số nguyên int)
    price = int(input("Price: "))
    # In xác nhận thông tin sản phẩm vừa nhập
    print(f"-> Đã nhập sản phẩm: {name}, Price: {price}")
