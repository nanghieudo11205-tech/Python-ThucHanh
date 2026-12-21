'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Viết chương trình giải hệ phương trình hai ẩn
'''
# Hệ phương trình dạng:
# a1*x + b1*y = c1
# a2*x + b2*y = c2

a1 = float(input("Nhập a1: "))
b1 = float(input("Nhập b1: "))
c1 = float(input("Nhập c1: "))

a2 = float(input("Nhập a2: "))
b2 = float(input("Nhập b2: "))
c2 = float(input("Nhập c2: "))

# Dùng quy tắc Cramer để giải hệ:
# D   = a1*b2 - a2*b1        (định thức của ma trận hệ số)
# Dx  = c1*b2 - c2*b1        (thay cột x bằng cột hệ số tự do)
# Dy  = a1*c2 - a2*c1        (thay cột y bằng cột hệ số tự do)
D = a1*b2 - a2*b1
Dx = c1*b2 - c2*b1
Dy = a1*c2 - a2*c1

if D != 0:
    # D khác 0 -> hệ có nghiệm duy nhất
    x = Dx / D
    y = Dy / D
    print(f"Hệ có nghiệm duy nhất: x = {x}, y = {y}")
else:
    # D = 0: hệ vô nghiệm hoặc vô số nghiệm, xét thêm Dx, Dy
    if Dx == 0 and Dy == 0:
        # Cả 2 phương trình trùng nhau (hoặc tỉ lệ) -> vô số nghiệm
        print("Hệ có VÔ SỐ NGHIỆM.")
    else:
        # D = 0 nhưng Dx hoặc Dy khác 0 -> hệ vô nghiệm
        print("Hệ VÔ NGHIỆM.")