'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Nhập a, b và đổi giá trị 2 số a, b cho nhau
'''
# Nhập 2 số a, b từ bàn phím
a = float(input("Nhập a: "))
b = float(input("Nhập b: "))

print(f"Trước khi hoán đổi: a = {a}, b = {b}")

# Hoán đổi giá trị a và b cho nhau
temp = a     # dùng biến tạm 'temp' để lưu giữ giá trị của a trước khi bị ghi đè
a = b        # gán giá trị của b cho a
b = temp     # gán giá trị a ban đầu (đang lưu trong temp) cho b

print(f"Sau khi hoán đổi: a = {a}, b = {b}")