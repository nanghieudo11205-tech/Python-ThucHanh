'''
Name: Đỗ Năng Hiệu
Date: 4/10/2026
Mô tả yêu cầu: Nhập vào 1 số từ 0 đến 9 và in ra chữ số tương ứng
'''

# Nhập một số nguyên từ bàn phím
n = int(input("Nhập một số từ 0 đến 9: "))

# Danh sách lưu các từ đọc tương ứng với từng chỉ số từ 0 đến 9
chu_so = [
    "Không", "Một", "Hai", "Ba", "Bốn", 
    "Năm", "Sáu", "Bảy", "Tám", "Chín"
]

# Kiểm tra xem số n có nằm trong đoạn từ 0 đến 9 hay không
if 0 <= n <= 9:
    # Lấy từ tương ứng theo chỉ số index n trong danh sách chu_so
    print(f"Số {n} đọc là: {chu_so[n]}")
else:
    # Thông báo lỗi nếu người dùng nhập số ngoài phạm vi từ 0 đến 9
    print("Vui lòng chỉ nhập số trong khoảng từ 0 đến 9!")
