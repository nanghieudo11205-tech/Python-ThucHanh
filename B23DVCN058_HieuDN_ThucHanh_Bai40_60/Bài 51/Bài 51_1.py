'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập vào một số nguyên dương n từ bàn phím.
'''

# === PHẦN 1: Nhập số nguyên dương n từ bàn phím ===

# Vòng lặp kiểm tra tính hợp lệ của số nguyên dương n
while True:
    # Nhập giá trị n từ bàn phím và ép kiểu thành số nguyên int
    n = int(input("Enter n: "))
    # Điều kiện n là số nguyên dương: n > 0
    if n > 0:
        break  # Thoát vòng lặp khi n > 0 hợp lệ
    # Thông báo lỗi nếu n <= 0
    print("Giá trị không hợp lệ! Vui lòng nhập số nguyên dương (n > 0).")

# Hiển thị số nguyên dương n vừa nhập
print(f"Số nguyên dương đã nhập: n = {n}")
