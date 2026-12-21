'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số lượng nhân viên n từ bàn phím (n >= 1).
'''

# === PHẦN 1: Nhập số lượng nhân viên n (n >= 1) ===

# Sử dụng vòng lặp kiểm tra tính hợp lệ của số lượng nhân viên
while True:
    # Nhập số lượng nhân viên n từ bàn phím và ép kiểu thành int
    n = int(input("Number of employees: "))
    # Điều kiện hợp lệ: n >= 1
    if n >= 1:
        break  # Thoát vòng lặp khi n hợp lệ
    # Thông báo lỗi nếu n < 1
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# In xác nhận số lượng nhân viên đã nhập
print(f"Số lượng nhân viên đã nhập: {n}")
