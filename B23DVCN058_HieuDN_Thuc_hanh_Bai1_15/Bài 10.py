'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: xét học bống đối với điểm trung bình
'''
#Nhập dữ liệu
x = float(input("Nhap diem trung binh cua ban: "))

#Xét điểm trung bình 
if(x >= 9):
    print("Bạn được học bổng là 5000000 đồng")
elif(x >= 8 and x < 9):
    print("Bạn được học bổng là 3000000 đồng")
elif(x >= 7 and x < 8):
    print("Bạn được học bổng là 1000000 đồng")
else:
    print("Bạn không được học bổng")