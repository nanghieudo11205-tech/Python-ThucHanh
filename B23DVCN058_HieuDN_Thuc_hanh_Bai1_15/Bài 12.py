'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Nhập tuổi và đưa ra kết luận lứa tuổi 
'''

#Nhập dữ liệu
x = int(input("Nhap tuoi cua ban: "))

# Từ 0 - 2 tuổi là trẻ sơ sinh
if(x < 0 and x <= 2):
    print("Bạn là trẻ sơ sinh")

# Từ 3 - 10 tuổi là nhi đồng
elif(x > 2 and  x <= 10):
    print("Bạn là nhi đồng")

# Từ 11 - 17 tuổi là vị thành niên
elif(x > 10 and x <= 17):
    print("Bạn là vị thành niên")

# Từ 18 - 39 là thanh niên
elif(x > 17 and x <= 39):
    print("Bạn là thanh niên")

# Từ 40 - 50 là trung niên
elif(x > 39 and x <= 50):
    print("Bạn là trung niên")
    
# Trên 50 là cao niên
else:
    print("Bạn là cao niên")