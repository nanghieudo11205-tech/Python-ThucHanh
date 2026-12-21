'''
Name: Đỗ Năng Hiệu
Date: 12/10/2026
Mô tả yêu cầu: Viết chương trình kết hợp hai từ điển bằng cách tính tổng giá trị các phần tử cùng key
'''

# Khởi tạo 2 từ điển ban đầu theo đề bài
d1 = {'a': 100, 'b': 200, 'c': 300}
d2 = {'a': 300, 'b': 200, 'd': 400}

# Khởi tạo từ điển kết quả sao chép từ d1
result = d1.copy()

# Duyệt qua các phần tử của d2
for key, value in d2.items():
    if key in result:
        result[key] += value
    else:
        result[key] = value

# In kết quả
print("d1 =", d1)
print("d2 =", d2)
print("Output =", result)