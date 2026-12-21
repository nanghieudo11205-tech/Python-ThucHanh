'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Nhập 4 số từ bàn phím a, b, c, d. Ví dụ nhập 4 số a=3, b=5, c=2, d=4.
❖ Hãy tìm và in ra giá trị lớn nhất (Max) và nhỏ nhất (Min) trong các số trên.
❖ Hãy in ra các số theo thứ tự tăng dần (2 3 4 5) và thứ tự giảm dần (5 4 3 2).
'''
# Nhập 4 số a, b, c, d 
a = float(input("Nhập a: "))
b = float(input("Nhập b: "))
c = float(input("Nhập c: "))
d = float(input("Nhập d: "))

# Đưa 4 số vào một danh sách (list) để dễ xử lý (tìm max/min, sắp xếp)
danh_sach = [a, b, c, d]

# Tìm giá trị lớn nhất và nhỏ nhất bằng hàm có sẵn của Python
gia_tri_max = max(danh_sach)   # max() trả về phần tử lớn nhất trong danh sách
gia_tri_min = min(danh_sach)   # min() trả về phần tử nhỏ nhất trong danh sách

print(f"Giá trị lớn nhất (Max): {gia_tri_max}")
print(f"Giá trị nhỏ nhất (Min): {gia_tri_min}")

# Sắp xếp tăng dần: sorted() trả về danh sách mới đã sắp xếp, không thay đổi danh sách gốc
tang_dan = sorted(danh_sach)

# Sắp xếp giảm dần: thêm tham số reverse=True để đảo ngược thứ tự sắp xếp
giam_dan = sorted(danh_sach, reverse=True)

# In danh sách tăng dần, dùng * để "mở" list thành các phần tử rời,
# sep=" " để các số cách nhau bằng khoảng trắng khi in
print("Thứ tự tăng dần:", *tang_dan, sep=" ")
print("Thứ tự giảm dần:", *giam_dan, sep=" ")