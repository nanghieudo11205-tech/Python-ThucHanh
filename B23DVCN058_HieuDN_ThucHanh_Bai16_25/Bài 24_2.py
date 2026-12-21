'''
Name: Đỗ Năng Hiệu
Date: 29/09/2026
Mô tả yêu cầu: Nhập số nguyên dương N và tính tổng các chữ số của N.
'''

# Nhập số nguyên dương N từ bàn phím.
n = int(input("Nhập số nguyên dương N: "))

# Kiểm tra điều kiện của dữ liệu đầu vào.
if n <= 0:
    print("N phải là số nguyên dương.")
else:
    n_ban_dau = n
    tong_chu_so = 0

    # Lấy chữ số cuối bằng phép chia lấy dư cho 10,
    # rồi bỏ chữ số đó bằng phép chia nguyên cho 10.
    while n > 0:
        tong_chu_so += n % 10
        n //= 10

    # Hiển thị tổng các chữ số.
    print(f"Tổng các chữ số của {n_ban_dau} là: {tong_chu_so}")
