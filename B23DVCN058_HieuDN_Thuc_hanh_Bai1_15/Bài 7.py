'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Viết chương trình nhập tháng và năm, xác định số ngày trong tháng đó. Nếu tháng không hợp lệ thì in ra thông báo "Tháng không hợp lệ"
'''

#Nhập dữ liệu
thang = int(input("Thang: "))

#Xác định số ngày trong tháng
#Xác định các tháng có 31 ngày
if thang in [1, 3, 5, 7, 8, 10, 12]:
    print("Thang", thang, "co 31 ngay")
    
#Xác định các tháng có 30 ngày
elif thang in [4, 6, 9, 11]:
    print("Thang", thang, "co 30 ngay")

#Xác định tháng 2 có 28 hoặc 29 ngày tùy năm nhuận hay không
elif thang == 2:
    nam = int(input("Nam: "))
    if (nam % 4 == 0 and nam % 100 != 0) or (nam % 400 == 0):
        print("Thang", thang, "co 29 ngay")
    else:
        print("Thang", thang, "co 28 ngay")
else:
    print("Thang khong hop le")