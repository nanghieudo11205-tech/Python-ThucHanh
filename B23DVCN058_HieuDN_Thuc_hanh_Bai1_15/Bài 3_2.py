'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Viết chương trình kiểm tra số n có là số chẵn hay số lẻ
'''
#Nhập dữ liệu
n = int(input("Nhập số n: "))

#Kiểm tra số n có là số chẵn hay số lẻ

if n % 2 == 0: # Nếu n chia hết cho 2 là số chẵn
    print("Số n là số chẵn")
else:
    print("Số n là số lẻ")