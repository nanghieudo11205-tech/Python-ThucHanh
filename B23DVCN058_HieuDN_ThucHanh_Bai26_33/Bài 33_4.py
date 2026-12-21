'''
Name: Đỗ Năng Hiệu
Date: 8/10/2026
Mô tả yêu cầu: 
'''
# Bài 33_4: Mở rộng bài toán "Trâu và Cỏ" tổng quát
# Nhập số trâu tổng cộng (N) và số bó cỏ tổng cộng (M) từ bàn phím

print("--- BÀI TOÁN TỔNG QUÁT: N TRÂU, M BÓ CỎ ---")

# Nhập số trâu N và số bó cỏ M
n = int(input("Nhập tổng số con trâu (N): "))
m = int(input("Nhập tổng số bó cỏ (M): "))

dem = 0
print(f"\nKết quả tìm kiếm cho {n} trâu và {m} bó cỏ:")

# Duyệt số trâu đứng x: tối đa ăn hết m bó cỏ (x * 5 <= m)
for x in range(1, m // 5 + 1):
    # Duyệt số trâu nằm y: tối đa ăn hết m bó cỏ (y * 3 <= m)
    for y in range(1, m // 3 + 1):
        # Tính số trâu già z từ tổng số trâu n
        z = n - x - y
        
        # Điều kiện:
        # 1. z > 0: phải có trâu già
        # 2. z % 3 == 0: số trâu già chia hết cho 3
        # 3. Tổng cỏ đúng bằng m
        if z > 0 and (z % 3 == 0) and (5 * x + 3 * y + z // 3 == m):
            dem += 1
            print(f"Phương án {dem}: Trâu đứng = {x:2d}, Trâu nằm = {y:2d}, Trâu già = {z:2d}")

if dem == 0:
    print("Không có phương án nào thỏa mãn đề bài!")
