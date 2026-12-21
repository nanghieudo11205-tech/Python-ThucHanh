'''
Name: Đỗ Năng Hiệu
Date: 15/10/2026
Mô tả yêu cầu: Hãy tạo ngẫu nhiên một mảng a gồm N phần tử nguyên sau đó thực hiện:
    - Loại bỏ bớt các phần tử có giá trị giống nhau sao cho mỗi giá trị chỉ xuất hiện
      trong a duy nhất 1 lần.
'''

import random

# Hàm tạo mảng ngẫu nhiên N phần tử
def tao_mang_ngau_nhien(n):
    return [random.randint(1, 50) for _ in range(n)]

# Hàm loại bỏ các phần tử trùng lặp
def loai_bo_trung_lap(a):
    ket_qua = []
    for x in a:
        if x not in ket_qua:
            ket_qua.append(x)
    return ket_qua

n = int(input("Nhập số phần tử N của mảng: "))

a = tao_mang_ngau_nhien(n)
print("Mảng a ban đầu được tạo ngẫu nhiên:", a)

a_khong_trung = loai_bo_trung_lap(a)
print("Mảng a sau khi loại bỏ phần tử trùng nhau:", a_khong_trung)