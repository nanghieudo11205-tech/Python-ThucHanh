'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Nhập vào năm sản xuất của một chiếc máy tính, sau đó đưa ra đề xuất đối với máy tính
'''
Nam_san_xuat = int(input("Nhập năm sản xuất của máy tính: "))

if Nam_san_xuat >= 15:
    print("Thay the")
elif Nam_san_xuat >= 10 and Nam_san_xuat < 15:
    print("Bao tri")
else:
    print("Khong co de xuat")