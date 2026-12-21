'''
Name: Đỗ Năng Hiệu
Date: 12/10/2026
Mô tả yêu cầu: Viết chương trình tính tổng của các phần tử có value là số trong một từ điển.
'''

# Khởi tạo từ điển mẫu
dict = {
    'a': 100,
    'b': 200,
    'c': 300,
    'd': 'Python',
    'e': 400.5
}

# Khởi tạo biến tổng
total = 0

# Duyệt qua các phần tử trong từ điển
for value in dict.values():
    if type(value) in (int, float):  # Kiểm tra xem value có phải là số không
        total += value

#In kết quả
print("Từ điển ban đầu:", dict)
print("Tổng của các phần tử có value là số:", total)