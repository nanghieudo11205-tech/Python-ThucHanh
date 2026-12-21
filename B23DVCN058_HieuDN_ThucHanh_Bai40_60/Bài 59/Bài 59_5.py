'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình quản lý thông tin sản phẩm bằng Dictionary, hiển thị danh sách và tìm sản phẩm có giá cao nhất.
'''

# === PHẦN 1: Nhập từ bàn phím số lượng sản phẩm n (n >= 1) ===
print("Input:")

while True:
    n = int(input("Number of products: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# === PHẦN 3: Khởi tạo Dictionary lưu sản phẩm ===
# - Key: Tên sản phẩm
# - Value: Giá bán
products = {}

# === PHẦN 2: Nhập thông tin từng sản phẩm ===
for i in range(n):
    name = input("Product name: ")
    price = int(input("Price: "))
    products[name] = price

# === PHẦN 4: Hiển thị danh sách sản phẩm theo đúng định dạng ===
print()
print("Output:")
print("Product list:")
for name, price in products.items():
    print(f"{name}: {price}")

# === PHẦN 5: Tìm và hiển thị sản phẩm có giá cao nhất ===

# Khởi tạo biến lưu tên sản phẩm đắt nhất và mức giá cao nhất tạm thời
max_product = None
max_price = -1  # Gán giá trị ban đầu là số âm để mọi giá thực tế đều lớn hơn

# Duyệt qua tất cả các cặp sản phẩm và giá trong dictionary
for name, price in products.items():
    # Nếu giá của sản phẩm hiện tại lớn hơn mức giá cao nhất đang giữ
    if price > max_price:
        # Cập nhật mức giá kỷ lục mới
        max_price = price
        # Ghi nhận tên của sản phẩm đạt mức giá kỷ lục này
        max_product = name

# In sản phẩm có giá cao nhất ra màn hình
print()
print(f"Most expensive product: {max_product}")
print(f"Price: {max_price}")