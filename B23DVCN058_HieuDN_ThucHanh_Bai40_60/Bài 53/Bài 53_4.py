'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số nguyên dương n (n >= 1), gọi hàm đệ quy sum_recursive(n) và hiển thị kết quả ra màn hình.
'''

# === PHẦN 2 + 3: Xây dựng hàm đệ quy sum_recursive(n) ===

def sum_recursive(n):
    """
    Hàm đệ quy tính tổng 1 + 2 + ... + n:
    - Điều kiện cơ sở (Base case): Nếu n == 1 trả về 1
    - Bước đệ quy (Recursive step): Nếu n > 1 trả về n + sum_recursive(n - 1)
    """
    if n == 1:
        return 1
    return n + sum_recursive(n - 1)

# === PHẦN 1 + 4: Chương trình chính ===
print("Input:")
# 1. Nhập số nguyên dương n từ bàn phím (n >= 1) với kiểm tra tính hợp lệ
while True:
    n = int(input("Enter n: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập số nguyên dương (n >= 1).")

print()
print("Output:")
# 4. Gọi hàm sum_recursive(n) để tính tổng và nhận kết quả trả về
total = sum_recursive(n)

# Hiển thị kết quả tổng theo đúng định dạng yêu cầu
print(f"Sum = {total}")
