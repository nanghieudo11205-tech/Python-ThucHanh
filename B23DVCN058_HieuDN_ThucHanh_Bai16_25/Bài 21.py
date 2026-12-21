'''
Name: Đỗ Năng Hiệu
Date: 29/09/2026
Mô tả yêu cầu: Viết chương trình nhập n từ bàn phím và tính n!
'''

# Nhập số nguyên n từ bàn phím.
n = int(input("Nhập n: "))

# Giai thừa chỉ được xác định với số nguyên không âm.
if n < 0:
    print("n phải là số nguyên không âm.")
else:
    # Khởi tạo tích bằng 1. Trường hợp 0! cũng có kết quả là 1.
    giai_thua = 1

    # Nhân lần lượt các số từ 1 đến n.
    for i in range(1, n + 1):
        giai_thua *= i

    # Hiển thị kết quả giai thừa.
    print(f"{n}! = {giai_thua}")

