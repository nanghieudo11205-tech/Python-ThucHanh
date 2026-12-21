'''
Name: Đỗ Năng Hiệu
Date: 4/11/2026
Mô tả yêu cầu: Viết chương trình nhập từ bàn phím một số nguyên n. Xây dựng hàm is_even_odd(n) để kiểm tra số chẵn/lẻ và hiển thị thông báo kết quả.
'''

# === PHẦN 2: Xây dựng hàm is_even_odd(n) ===

def is_even_odd(n):
    """
    Hàm kiểm tra số nguyên n là số chẵn hay số lẻ.
    - Trả về True nếu n là số chẵn.
    - Trả về False nếu n là số lẻ.
    """
    if n % 2 == 0:
        return True
    else:
        return False

# === PHẦN 1 + 3 + 4: Chương trình chính ===

# 1. Nhập từ bàn phím một số nguyên n
n = int(input("Enter n: "))

# 3. Gọi hàm is_even_odd(n) trong chương trình chính
# 4. Dựa vào giá trị trả về của hàm, hiển thị thông báo
if is_even_odd(n):
    print(f"{n} is an even number.")
else:
    print(f"{n} is an odd number.")
