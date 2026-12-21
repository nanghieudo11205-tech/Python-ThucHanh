'''
Name: Đỗ Năng Hiệu
Date: 29/09/2026
Mô tả yêu cầu: Nhập số nguyên dương N xem có bao nhiêu chữ số
'''

# Nhập số nguyên dương N từ bàn phím.
n = int(input("Nhập số nguyên dương N: "))

# Kiểm tra điều kiện của dữ liệu đầu vào.
if n <= 0:
    print("N phải là số nguyên dương.")
else:
    # Lưu lại giá trị ban đầu để hiển thị trong kết quả.
    n_ban_dau = n
    so_chu_so = 0

    # Mỗi lần chia nguyên cho 10 sẽ bỏ đi một chữ số ở bên phải.
    # Lặp đến khi n bằng 0 để đếm được toàn bộ chữ số.
    while n > 0:
        so_chu_so += 1
        n //= 10

    # Hiển thị số lượng chữ số của N.
    print(f"Số {n_ban_dau} có {so_chu_so} chữ số.")
