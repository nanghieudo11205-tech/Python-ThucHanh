'''
Name: Đỗ Năng Hiệu
Date: 3/11/2026
Mô tả yêu cầu: Viết chương trình nhập vào một số nguyên n từ bàn phím (n >= 1) và sử dụng vòng lặp để in ra màn hình 1 dãy số theo quy luật.
'''

# === PHẦN 1: Nhập số nguyên dương n ===

while True:
    n = int(input("Nhập n (n >= 1): "))  # Nhập n từ bàn phím
    if n >= 1:
        break  # Thoát vòng lặp nếu n hợp lệ
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# === PHẦN 2: Sử dụng vòng lặp để in dãy số theo quy luật ===

# Vòng lặp ngoài: i chạy từ n xuống 1, mỗi giá trị i là số bắt đầu của mỗi dòng
# range(n, 0, -1) tạo dãy: n, n-1, n-2, ..., 2, 1
for i in range(n, 0, -1):
    
    # Vòng lặp trong: j chạy từ i xuống 1, in các số trên mỗi dòng
    # range(i, 0, -1) tạo dãy: i, i-1, i-2, ..., 2, 1
    for j in range(i, 0, -1):
        # end=" " để in các số cách nhau bởi 1 khoảng trắng (không xuống dòng)
        print(j, end=" ")
    
    # Sau khi in xong 1 dòng, print() xuống dòng mới
    print()
