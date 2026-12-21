'''
Name: Đỗ Năng Hiệu
Date: 8/10/2026
Mô tả yêu cầu: Giải bài toán dân gian "Trăm trâu, trăm cỏ"
'''
# Phương pháp 1: Duyệt vét cạn (Brute Force) với 3 vòng lặp lồng nhau

print("--- GIẢI BÀI TOÁN TRĂM TRÂU TRĂM CỎ (CÁCH 1: 3 VÒNG LẶP) ---")

# Đếm số lượng nghiệm (phương án) tìm được
dem = 0

# Vòng lặp 1: Duyệt số trâu đứng x (từ 1 đến tối đa 20 con, vì 20 * 5 = 100 bó cỏ)
for x in range(1, 21):
    # Vòng lặp 2: Duyệt số trâu nằm y (từ 1 đến tối đa 33 con, vì 33 * 3 = 99 bó cỏ)
    for y in range(1, 34):
        # Vòng lặp 3: Duyệt số trâu già z (từ 1 đến 100 con)
        for z in range(1, 101):
            # Điều kiện 1: Tổng số trâu phải bằng 100 (Trăm trâu)
            # Điều kiện 2: Số trâu già phải chia hết cho 3 (Ba trâu già ăn một)
            # Điều kiện 3: Tổng số cỏ ăn phải bằng 100 (Trăm cỏ)
            if (x + y + z == 100) and (z % 3 == 0) and (5 * x + 3 * y + z // 3 == 100):
                dem += 1
                # In ra phương án nghiệm thỏa mãn đề bài
                print(f"Phương án {dem}: Trâu đứng = {x:2d} con, Trâu nằm = {y:2d} con, Trâu già = {z:2d} con")
