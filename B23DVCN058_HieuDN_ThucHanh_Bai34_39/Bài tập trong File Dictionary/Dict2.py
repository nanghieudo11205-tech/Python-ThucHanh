'''
Name: Đỗ Năng Hiệu
Date: 12/10/2026
Mô tả yêu cầu: Sử dụng dict đếm số lần xuất hiện của các phần tử trong danh sách
'''

# Khởi tạo danh sách các phần tử ban đầu
list = ['a', 1, 1, 'b', 4, 4, 'a', 2]

# Khởi tạo dictionary để lưu số lần xuất hiện
result = {}

# Đếm số lần xuất hiện của từng phần tử
for item in list:
    if item in result:
        result[item] += 1
    else:
        result[item] = 1

# In kết quả
print("Danh sách:", list)
print("Kết quả:", result)
