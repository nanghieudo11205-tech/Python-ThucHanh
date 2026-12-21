'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: In ra các số từ 99 đến 1 mà chia hết cho 7
'''

for i in range(99, 0, -1):   # bắt đầu từ 99, giảm dần, dừng khi tới 0 (không in số 0)
    if i % 7 == 0:            # kiểm tra i có chia hết cho 7 không (số dư = 0)
        print(i)               # nếu chia hết thì in ra màn hình