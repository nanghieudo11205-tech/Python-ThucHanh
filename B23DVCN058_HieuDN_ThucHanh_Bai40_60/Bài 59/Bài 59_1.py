'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số lượng sản phẩm n từ bàn phím (n >= 1).
'''

# === PHẦN 1: Nhập số lượng sản phẩm n (n >= 1) ===

# Sử dụng vòng lặp kiểm tra tính hợp lệ của số lượng sản phẩm
while True:
    # Nhập số nguyên n từ bàn phím
    n = int(input("Number of products: "))
    # Điều kiện hợp lệ: n >= 1
    if n >= 1:
        break  # Thoát khỏi vòng lặp khi n hợp lệ
    # Thông báo lỗi nếu n < 1
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# In xác nhận số lượng sản phẩm đã nhập
print(f"Số lượng sản phẩm đã nhập: {n}")
