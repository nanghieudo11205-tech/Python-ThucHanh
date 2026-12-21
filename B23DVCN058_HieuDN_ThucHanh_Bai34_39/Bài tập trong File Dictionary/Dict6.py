'''
Name: Đỗ Năng Hiệu
Date: 12/10/2026
Mô tả yêu cầu: Viết chương trình đếm số lượng các phần tử có giá trị là một danh sách trong một từ điển
'''

# Khởi tạo một từ điển mẫu bất kỳ
dict = {
    'A': [1, 2, 3],
    'B': 'Python',
    'C': [4, 5],
    'D': 100,
    'E': ['apple', 'banana', 'orange', 'grape'],
    'F': 3.14
}

# Đếm số lượng phần tử có giá trị là một danh sách (list)
count = 0
for value in dict.values():
    if isinstance(value, list):
        count += 1

# In kết quả
print("Từ điển ban đầu:", dict)
print("Số lượng phần tử có giá trị là một danh sách:", count)