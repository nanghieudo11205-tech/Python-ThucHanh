'''
Name: Đỗ Năng Hiệu
Date: 8/10/2026
Mô tả yêu cầu: 
'''
# Bài 33_2: Giải bài toán "Trăm trâu, trăm cỏ"
# Phương pháp 2: Tối ưu với 2 vòng lặp (suy ra z = 100 - x - y từ dữ kiện "Trăm trâu")

print("--- GIẢI BÀI TOÁN TRĂM TRÂU TRĂM CỎ (CÁCH 2: 2 VÒNG LẶP) ---")

# Khởi tạo biến đếm số phương án tìm được
dem = 0

# Vòng lặp duyệt số trâu đứng x (tối đa 20 con)
for x in range(1, 21):
    # Vòng lặp duyệt số trâu nằm y (tối đa 33 con)
    for y in range(1, 34):
        # Từ dữ kiện "Trăm trâu": x + y + z = 100 => z = 100 - x - y
        z = 100 - x - y
        
        # Kiểm tra điều kiện:
        # 1. z > 0: phải có trâu già
        # 2. z % 3 == 0: số trâu già phải chia hết cho 3 (Ba trâu già ăn một)
        # 3. 5*x + 3*y + z//3 == 100: tổng số cỏ ăn bằng 100 bó (Trăm cỏ)
        if z > 0 and (z % 3 == 0) and (5 * x + 3 * y + z // 3 == 100):
            dem += 1
            print(f"Phương án {dem}: Trâu đứng = {x:2d} con, Trâu nằm = {y:2d} con, Trâu già = {z:2d} con")
