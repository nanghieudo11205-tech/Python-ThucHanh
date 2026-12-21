'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Viết chương trình nhập lương và số giờ làm việc trong tháng của 1 nhân viên, xác định tiền thưởng.
'''

# Nhập dữ liệu
luong = float(input("Nhập lương của nhân viên: "))
gio_lam = float(input("Nhập số giờ làm việc trong tháng: "))

# Xác định thưởng theo quy định
if gio_lam >= 200:
    thuong = 0.2 * luong
elif gio_lam >= 100 and gio_lam < 200:  
    thuong = 0.1 * luong
else:
    thuong = 0

# In kết quả
print(f"Lương: {luong:,.0f} VND")
print(f"Giờ làm việc: {gio_lam} giờ")
print(f"Thưởng: {thuong:,.0f} VND")