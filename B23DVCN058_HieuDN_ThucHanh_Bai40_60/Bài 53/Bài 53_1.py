'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập vào một số nguyên dương n từ bàn phím (n >= 1).
'''

# === PHẦN 1: Nhập số nguyên dương n từ bàn phím ===

# Vòng lặp while True kiểm tra tính hợp lệ của đầu vào
while True:
    # Nhập giá trị n từ bàn phím và chuyển sang số nguyên
    n = int(input("Enter n: "))
    # Điều kiện hợp lệ: n phải lớn hơn hoặc bằng 1
    if n >= 1:
        break  # Thoát khỏi vòng lặp khi n hợp lệ
    # In thông báo lỗi nếu nhập số nhỏ hơn 1
    print("Giá trị không hợp lệ! Vui lòng nhập số nguyên dương (n >= 1).")

# Hiển thị số nguyên dương n đã nhập thành công
print(f"Số nguyên dương đã nhập: n = {n}")
