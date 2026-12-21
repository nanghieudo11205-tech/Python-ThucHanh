'''
Name: Đỗ Năng Hiệu
Date: 3/11/2026
Mô tả yêu cầu: Viết chương trình nhập vào một số nguyên n từ bàn phím (n >= 1) và hiện thị kết quả đúng theo định dạng yêu cầu.
'''

# === Nhập số nguyên dương n ===

while True:
    n = int(input("Enter size n (n >= 1): "))  # Nhập n từ bàn phím
    if n >= 1:
        break  # Thoát vòng lặp nếu n hợp lệ
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

print()  # In dòng trống để tách phần nhập và phần kết quả cho rõ ràng

# === In dãy số căn lề trái tạo hình tam giác vuông ===

# Vòng lặp ngoài: i chạy từ n xuống 1
# Mỗi lần lặp, i là số bắt đầu (lớn nhất) của dòng đó
for i in range(n, 0, -1):
    
    # Tạo chuỗi các số từ i xuống 1, ngăn cách bằng khoảng trắng
    # range(i, 0, -1) → dãy: i, i-1, ..., 2, 1
    # str(j) chuyển số j thành chuỗi để nối lại
    # " ".join(...) nối các phần tử bằng dấu cách
    dong = " ".join(str(j) for j in range(i, 0, -1))
    
    # In chuỗi dòng ra màn hình (căn lề trái - mặc định)
    print(dong)
