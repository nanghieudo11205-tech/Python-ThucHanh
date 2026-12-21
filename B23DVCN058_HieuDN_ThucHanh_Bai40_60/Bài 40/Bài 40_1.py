'''
Name: Đỗ Năng Hiệu
Date: 3/11/2026
Mô tả yêu cầu: Viết chương trình nhập vào một số nguyên n từ bàn phím (n >= 1).    
'''

# === PHẦN 1: Nhập số nguyên dương n từ bàn phím ===

# Sử dụng vòng lặp while True để lặp liên tục cho đến khi người dùng nhập đúng
while True:
    # input() đọc chuỗi từ bàn phím, int() chuyển chuỗi thành số nguyên
    n = int(input("Nhập n (n >= 1): "))
    
    # Kiểm tra điều kiện n >= 1, nếu đúng thì thoát vòng lặp bằng break
    if n >= 1:
        break  # Thoát vòng lặp khi nhập đúng yêu cầu
    
    # Nếu n < 1 thì thông báo lỗi và vòng lặp tiếp tục yêu cầu nhập lại
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# In ra giá trị n 
print(f"Bạn đã nhập n = {n}")
