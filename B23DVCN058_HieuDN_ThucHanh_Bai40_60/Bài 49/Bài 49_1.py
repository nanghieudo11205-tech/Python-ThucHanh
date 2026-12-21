'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập từ bàn phím số lượng khách hàng n (n >= 1).
'''

# === PHẦN 1: Nhập từ bàn phím số lượng khách hàng n (n >= 1) ===

# Sử dụng vòng lặp vô hạn while True để liên tục yêu cầu nhập cho đến khi n hợp lệ
while True:
    # int(input(...)): Nhập chuỗi từ bàn phím và ép kiểu sang số nguyên int
    n = int(input("Number of customers: "))
    # Kiểm tra điều kiện n phải lớn hơn hoặc bằng 1
    if n >= 1:
        # Nếu n hợp lệ, sử dụng lệnh break để thoát khỏi vòng lặp nhập
        break
    # Thông báo lỗi nếu người dùng nhập n < 1 và vòng lặp tiếp tục
    print("Giá trị không hợp lệ! Vui lòng nhập số lượng khách hàng n >= 1.")

# Hiển thị số lượng khách hàng vừa nhập thành công để kiểm tra
print(f"Số lượng khách hàng: {n}")
