'''
Name: Đỗ Năng Hiệu
Date: 12/10/2026
Mô tả yêu cầu: Viết chương trình in ra một từ điển có key từ 1 đến 15 và value là bình phương của keys
'''

# Khởi tạo từ điển
dict = {}

# Tạo key từ 1 đến 15 với value là bình phương của key
for i in range(1,16):
    dict[i] = i ** 2

# In kết quả
print("Từ điển gồm các key từ 1 đến 15 và value là bình phương:")
print(dict)