'''
Name: Đỗ Năng Hiệu
Date: 29/09/2026
Mô tả yêu cầu: Nhập N bất kỳ và kiểm tra N là số nguyên tố không
'''

# Nhập số nguyên N từ bàn phím.
n = int(input("Nhập N: "))

# Số nguyên tố phải là số nguyên dương lớn hơn 1.
if n <= 1:
    print(f"{n} không phải là số nguyên tố.")
else:
    # Ban đầu giả sử n là số nguyên tố.
    la_so_nguyen_to = True

    # Chỉ cần kiểm tra các ước từ 2 đến căn bậc hai của n.
    # Nếu n có ước lớn hơn căn(n), nó sẽ có một ước tương ứng nhỏ hơn căn(n).
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            # n chia hết cho i nên n không phải là số nguyên tố.
            la_so_nguyen_to = False
            break

    # Thông báo kết quả kiểm tra.
    if la_so_nguyen_to:
        print(f"{n} là số nguyên tố.")
    else:
        print(f"{n} không phải là số nguyên tố.")
