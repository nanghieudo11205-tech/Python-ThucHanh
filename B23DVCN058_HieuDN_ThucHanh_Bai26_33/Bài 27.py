'''
Name: Đỗ Năng Hiệu
Date: 4/10/2026
Mô tả yêu cầu: Tính tổng bình phương các số lẻ từ 1 đến N: S = 1^2 + 3^2 + 5^2 + ...
'''

# Nhập số nguyên N từ bàn phím và ép sang kiểu số nguyên (int)
n = int(input("Nhập số nguyên N: "))

# Kiểm tra điều kiện N hợp lệ (phải từ 1 trở lên)
if n < 1:
    print("Vui lòng nhập N >= 1!")
else:
    # Khởi tạo biến tổng s = 0 để lưu trữ tổng bình phương
    s = 0
    
    # Duyệt qua các số từ 1 đến N với bước nhảy là 2 (chỉ duyệt các số lẻ: 1, 3, 5, ...)
    for i in range(1, n + 1, 2):
        # Cộng dồn bình phương của số lẻ i (i ** 2) vào biến tổng s
        s += i ** 2
        
    # In kết quả tổng bình phương các số lẻ ra màn hình
    print(f"Tổng bình phương các số lẻ từ 1 đến {n} là: {s}")
