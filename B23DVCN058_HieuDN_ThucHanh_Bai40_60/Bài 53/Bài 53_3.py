'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Xây dựng hàm đệ quy sum_recursive(n) tính tổng 1 + 2 + ... + n theo công thức quy nạp.
'''

# === PHẦN 2 + 3: Xây dựng hàm đệ quy sum_recursive(n) ===

def sum_recursive(n):
    """
    Tính tổng 1 + 2 + ... + n theo công thức quy nạp toán học:
    - Trường hợp cơ sở: S(1) = 1 (khi n = 1)
    - Bước đệ quy: S(n) = n + S(n - 1) (khi n > 1)
    """
    # Điểm dừng đệ quy: Với n = 1, trả về giá trị 1
    if n == 1:
        return 1
    # Lời gọi đệ quy thu nhỏ bài toán về kích thước n - 1
    return n + sum_recursive(n - 1)

# Thử nghiệm hàm với một số n bất kỳ (ví dụ n = 5)
n = 5
total = sum_recursive(n)
print(f"Tổng S({n}) = 1 + 2 + ... + {n} = {total}")
