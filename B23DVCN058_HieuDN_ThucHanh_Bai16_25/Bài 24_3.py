'''
Name: Đỗ Năng Hiệu
Date: 29/09/2026
Mô tả yêu cầu: Nhập số nguyên dương N và tìm chữ số lớn nhất của N.
'''

# Nhập số nguyên dương N từ bàn phím.
n = int(input("Nhập số nguyên dương N: "))

# Kiểm tra điều kiện của dữ liệu đầu vào.
if n <= 0:
    print("N phải là số nguyên dương.")
else:
    n_ban_dau = n
    chu_so_lon_nhat = 0

    # Duyệt từng chữ số của N để so sánh với chữ số lớn nhất hiện có.
    while n > 0:
        chu_so_hien_tai = n % 10
        if chu_so_hien_tai > chu_so_lon_nhat:
            chu_so_lon_nhat = chu_so_hien_tai
        n //= 10

    # Hiển thị chữ số lớn nhất tìm được.
    print(f"Chữ số lớn nhất của {n_ban_dau} là: {chu_so_lon_nhat}")
