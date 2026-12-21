'''
Name: Đỗ Năng Hiệu
Date: 8/10/2026
Mô tả yêu cầu: 
'''
# Bài 33_5: Giải bài toán "Trăm trâu, trăm cỏ" với định dạng bảng kết quả chi tiết
# Hiển thị và kiểm chứng đầy đủ số trâu, số cỏ đã ăn

print("=" * 65)
print(f"{'BẢNG KẾT QUẢ GIẢI BÀI TOÁN TRĂM TRÂU TRĂM CỎ':^65}")
print("=" * 65)
print(f"| {'STT':^5} | {'Trâu đứng':^12} | {'Trâu nằm':^12} | {'Trâu già':^12} | {'Tổng cỏ':^10} |")
print("-" * 65)

dem = 0

# Duyệt số trâu đứng x từ 1 đến 20
for x in range(1, 21):
    # Duyệt số trâu nằm y từ 1 đến 33
    for y in range(1, 34):
        # Tính số trâu già z
        z = 100 - x - y
        
        # Điều kiện: trâu già > 0, chia hết cho 3 và ăn đủ 100 bó cỏ
        if z > 0 and (z % 3 == 0):
            tong_co = 5 * x + 3 * y + z // 3
            if tong_co == 100:
                dem += 1
                print(f"| {dem:^5} | {x:^12} | {y:^12} | {z:^12} | {tong_co:^10} |")

print("=" * 65)
print(f"-> Tổng cộng có {dem} phương án thỏa mãn.")
