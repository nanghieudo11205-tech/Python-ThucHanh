'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số nguyên dương n và thực hiện đảo ngược thứ tự các chữ số của n.
'''

# === PHẦN 1: Nhập số nguyên dương n ===

while True:
    n = int(input("Enter n: "))
    if n > 0:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập số nguyên dương (n > 0).")

# === PHẦN 2: Đảo ngược thứ tự các chữ số của n ===
# Thuật toán toán học:
# 1. Lấy chữ số cuối cùng bằng phép chia lấy dư: digit = temp % 10
# 2. Dịch chuyển các chữ số của reversed_n sang trái và cộng digit vào: reversed_n = reversed_n * 10 + digit
# 3. Loại bỏ chữ số cuối cùng bằng phép chia lấy phần nguyên: temp //= 10

reversed_n = 0   # Biến chứa kết quả số đảo ngược, ban đầu gán bằng 0
temp = n         # Dùng biến tạm temp để xử lý, giữ nguyên giá trị gốc của n

# Lặp cho đến khi biến tạm temp giảm về 0
while temp > 0:
    digit = temp % 10                     # temp % 10: Lấy chữ số hàng đơn vị (chữ số cuối cùng)
    reversed_n = reversed_n * 10 + digit  # Nhân 10 để tạo hàng mới rồi cộng chữ số vừa lấy
    temp //= 10                          # temp // 10: Loại bỏ chữ số hàng đơn vị vừa lấy

# In số ban đầu và số sau khi đảo ngược ra màn hình
print(f"Số ban đầu: {n}")
print(f"Số sau khi đảo ngược: {reversed_n}")
