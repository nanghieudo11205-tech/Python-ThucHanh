'''
Name: Đỗ Năng Hiệu
Date: 15/10/2026
Mô tả yêu cầu: Hãy tạo ngẫu nhiên một mảng a gồm N phần tử nguyên sau đó thực hiện:
    - Sắp xếp a theo thứ tự tăng dần
'''

import random

# Hàm tạo mảng ngẫu nhiên N phần tử
def tao_mang_ngau_nhien(n):
    return [random.randint(1, 50) for _ in range(n)]

# Hàm sắp xếp mảng theo thứ tự tăng dần
def sap_xep_tang_dan(a):
    return sorted(a)

n = int(input("Nhập số phần tử N của mảng: "))

a = tao_mang_ngau_nhien(n)
print("Mảng a ban đầu được tạo ngẫu nhiên:", a)

a_sap_xep = sap_xep_tang_dan(a)
print("Mảng a sau khi sắp xếp tăng dần:", a_sap_xep)