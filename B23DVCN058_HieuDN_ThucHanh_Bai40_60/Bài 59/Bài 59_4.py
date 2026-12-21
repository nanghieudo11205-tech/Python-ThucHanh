'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập thông tin sản phẩm và hiển thị danh sách các sản phẩm từ Dictionary.
'''

# === PHẦN 1: Nhập số lượng sản phẩm n ===

while True:
    n = int(input("Number of products: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# === PHẦN 3: Khởi tạo Dictionary ===
products = {}

# === PHẦN 2: Nhập thông tin sản phẩm ===
for i in range(n):
    name = input("Product name: ")
    price = int(input("Price: "))
    products[name] = price

# === PHẦN 4: Hiển thị danh sách sản phẩm theo định dạng yêu cầu ===

print("Product list:")
# products.items(): Lấy từng cặp (Key, Value) tương ứng (tên sản phẩm, giá bán)
for name, price in products.items():
    # In thông tin sản phẩm theo định dạng Name: Price
    print(f"{name}: {price}")
