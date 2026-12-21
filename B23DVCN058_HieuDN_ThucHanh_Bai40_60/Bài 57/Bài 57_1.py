'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số lượng phần tử n từ bàn phím (n > 0).
'''

# === PHẦN 1: Nhập số lượng phần tử n (n > 0) ===

# Sử dụng vòng lặp while True để đảm bảo người dùng nhập đúng số nguyên dương n > 0
while True:
    # int(input(...)): Nhận chuỗi nhập vào và ép kiểu thành số nguyên int
    n = int(input("Enter n: "))
    # Kiểm tra điều kiện n phải lớn hơn 0
    if n > 0:
        break  # Thoát khỏi vòng lặp khi giá trị n hợp lệ
    # In thông báo lỗi nếu n <= 0
    print("Giá trị không hợp lệ! Vui lòng nhập n > 0.")

# In xác nhận số lượng phần tử đã nhập
print(f"Số lượng phần tử đã nhập: n = {n}")
