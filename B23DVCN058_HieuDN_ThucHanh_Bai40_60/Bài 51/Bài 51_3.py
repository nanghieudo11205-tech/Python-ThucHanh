'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình Python nhập số nguyên dương n, đảo ngược thứ tự các chữ số và hiển thị kết quả.
'''

# === PHẦN 1: Nhập số nguyên dương n ===
print("Input:")

while True:
    n = int(input("Enter n: "))
    if n > 0:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập số nguyên dương (n > 0).")

# === PHẦN 2: Đảo ngược thứ tự các chữ số của n ===

reversed_n = 0   # Biến lưu trữ số nguyên sau khi đảo ngược các chữ số
temp = n         # Biến tạm giữ giá trị ban đầu để thực hiện phép chia

while temp > 0:
    # Trích xuất chữ số cuối cùng (temp % 10) và ghép vào hàng đơn vị của reversed_n
    reversed_n = reversed_n * 10 + temp % 10
    # Cắt bỏ chữ số cuối cùng của số temp
    temp //= 10

# === PHẦN 3: Hiển thị số sau khi đảo ngược ===

print("Output:")
# In kết quả số sau khi đảo ngược theo đúng định dạng
print(f"Reversed number: {reversed_n}")
