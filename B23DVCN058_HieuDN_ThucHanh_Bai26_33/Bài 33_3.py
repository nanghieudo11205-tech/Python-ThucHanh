'''
Name: Đỗ Năng Hiệu
Date: 8/10/2026
Mô tả yêu cầu: 
'''
# Bài 33_3: Giải bài toán "Trăm trâu, trăm cỏ"
# Phương pháp 3: Tối ưu toán học chỉ dùng 1 vòng lặp duy nhất (Độ phức tạp O(N))
# Biến đổi toán học:
#   (1) x + y + z = 100
#   (2) 5x + 3y + z/3 = 100 <=> 15x + 9y + z = 300
# Lấy (2) trừ (1): 14x + 8y = 200 <=> 7x + 4y = 100 <=> y = (100 - 7x) / 4
# Để y nguyên và dương thì (100 - 7x) phải chia hết cho 4 => x phải là bội của 4!

print("--- GIẢI BÀI TOÁN TRĂM TRÂU TRĂM CỎ (CÁCH 3: 1 VÒNG LẶP DUY NHẤT) ---")

dem = 0

# Duyệt x là bội số của 4 (bắt đầu từ 4, bước nhảy là 4, tối đa tới 20)
for x in range(4, 21, 4):
    # Tính trực tiếp số trâu nằm y
    y = (100 - 7 * x) // 4
    
    # Tính trực tiếp số trâu già z
    z = 100 - x - y
    
    # Kiểm tra điều kiện số trâu nằm y phải lớn hơn 0
    if y > 0:
        dem += 1
        print(f"Phương án {dem}: Trâu đứng = {x:2d} con, Trâu nằm = {y:2d} con, Trâu già = {z:2d} con")
