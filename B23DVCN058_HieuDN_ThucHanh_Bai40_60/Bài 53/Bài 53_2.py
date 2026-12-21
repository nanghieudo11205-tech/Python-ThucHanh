'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình xây dựng hàm đệ quy sum_recursive(n) nhận tham số n.
'''

# === PHẦN 2: Xây dựng hàm đệ quy sum_recursive(n) ===

def sum_recursive(n):
    """
    Hàm đệ quy tính tổng các số từ 1 đến n:
    - Điều kiện dừng (Base case): Nếu n == 1 thì trả về 1
    - Bước đệ quy (Recursive step): Nếu n > 1 thì trả về n + sum_recursive(n - 1)
    """
    # Base case: Khi n giảm về 1, bài toán cơ sở có kết quả là 1
    if n == 1:
        return 1
    # Recursive step: Tính tổng bằng cách cộng n với tổng của (n - 1) số trước đó
    return n + sum_recursive(n - 1)

# Kiểm thử nhanh hàm đệ quy với n = 5 (Tổng 1+2+3+4+5 = 15)
print("sum_recursive(5) =", sum_recursive(5))
