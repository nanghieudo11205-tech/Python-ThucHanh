'''
Name: Đỗ Năng Hiệu
Date: 4/10/2026
Mô tả yêu cầu: Tính tổng nghịch đảo S = 1 + 1/2 + 1/3 + ... + 1/N
'''

# Nhập số nguyên dương N từ bàn phím và chuyển đổi sang kiểu số nguyên (int)
n = int(input("Nhập số nguyên dương N: "))

# Kiểm tra điều kiện N phải là số nguyên dương (N > 0)
if n <= 0:
    print("Vui lòng nhập số nguyên dương N > 0!")
else:
    # Khởi tạo biến tổng S ban đầu bằng 0 (kiểu float) để tích lũy giá trị
    s = 0.0
    
    # Sử dụng vòng lặp for duyệt từ 1 đến N (range(1, n + 1))
    for i in range(1, n + 1):
        # Cộng dồn nghịch đảo của từng số i (1/i) vào biến tổng s
        s += 1 / i
    
    # In kết quả tổng S ra màn hình, định dạng lấy 4 chữ số phần thập phân
    print(f"Tổng S = 1 + 1/2 + ... + 1/{n} là: {s:.4f}")
