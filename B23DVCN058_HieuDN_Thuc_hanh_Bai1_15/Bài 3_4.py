'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: kiểm tra n có phải là số lẻ âm hay không.
'''
#Nhập dữ liệu
n = int(input("Nhập số nguyên n: "))

if n < 0 and n % 2 != 0:
    print(n, "là số lẻ âm")
else:
    print(n, "không phải là số lẻ âm")