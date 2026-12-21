'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập một số nguyên dương n từ bàn phím (n >= 1).
'''

# === PHẦN 1: Nhập một số nguyên dương n từ bàn phím (n >= 1) ===

# Sử dụng vòng lặp while True để kiểm tra tính hợp lệ của dữ liệu nhập
while True:
    # Nhập số nguyên n từ bàn phím
    n = int(input("Enter n: "))
    # Điều kiện hợp lệ: n phải là số nguyên lớn hơn hoặc bằng 1
    if n >= 1:
        break  # Thoát vòng lặp khi n hợp lệ
    # Thông báo lỗi nếu n < 1
    print("Giá trị không hợp lệ! Vui lòng nhập số nguyên dương n >= 1.")

# Hiển thị số n vừa nhập thành công
print(f"Số n đã nhập: {n}")
