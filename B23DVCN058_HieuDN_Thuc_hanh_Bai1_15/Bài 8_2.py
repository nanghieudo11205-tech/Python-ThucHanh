'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Viết chương trình giải phương trình bậc hai ax^2 + bx + c = 0
'''
import math   # thư viện toán học, dùng để tính căn bậc hai (sqrt)

# Nhập hệ số a, b, c
a = float(input("Nhập a: "))
b = float(input("Nhập b: "))
c = float(input("Nhập c: "))

if a == 0:
    # Nếu a = 0 thì đây không còn là phương trình bậc 2 nữa,
    # mà trở về phương trình bậc nhất: bx + c = 0
    if b == 0:
        if c == 0:
            print("Phương trình có VÔ SỐ NGHIỆM.")
        else:
            print("Phương trình VÔ NGHIỆM.")
    else:
        x = -c / b
        print(f"Phương trình bậc nhất có nghiệm: x = {x}")
else:
    # Tính delta (biệt thức) = b^2 - 4ac để xét số nghiệm
    delta = b**2 - 4*a*c

    if delta > 0:
        # delta > 0: phương trình có 2 nghiệm phân biệt
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        print(f"Phương trình có 2 nghiệm phân biệt: x1 = {x1}, x2 = {x2}")
    elif delta == 0:
        # delta = 0: phương trình có nghiệm kép (1 nghiệm duy nhất)
        x = -b / (2*a)
        print(f"Phương trình có nghiệm kép: x = {x}")
    else:
        # delta < 0: không có nghiệm thực (căn bậc hai của số âm)
        print("Phương trình VÔ NGHIỆM (không có nghiệm thực).")