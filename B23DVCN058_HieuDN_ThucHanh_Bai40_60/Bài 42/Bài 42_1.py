'''
Name: Đỗ Năng Hiệu
Date: 4/11/2026
Mô tả yêu cầu: Viết chương trình nhập từ bàn phím một số nguyên không âm n (n >= 0).
'''

# === PHẦN 1: Nhập từ bàn phím một số nguyên không âm n (n >= 0) ===

# Sử dụng vòng lặp while True để yêu cầu nhập cho đến khi n >= 0
while True:
    n = int(input("Enter n: "))
    if n >= 0:
        break  # Thoát vòng lặp khi n hợp lệ (n >= 0)
    print("Giá trị không hợp lệ! Vui lòng nhập số nguyên không âm (n >= 0).")

# Hiển thị số n đã nhập
print(f"Số nguyên không âm đã nhập: n = {n}")
