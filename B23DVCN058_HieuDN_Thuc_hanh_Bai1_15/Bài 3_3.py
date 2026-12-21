'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: kiểm tra n là số chẵn dương hay không.
'''

n = int(input("Nhập số nguyên n: "))

if n > 0 and n % 2 == 0:
    print(n, "là số chẵn dương")
else:
    print(n, "không phải là số chẵn dương")
