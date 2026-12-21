'''
Name: Đỗ Năng Hiệu
Date: 4/10/2026
Mô tả yêu cầu: Tìm USCLN và BSCNN của 2 số nguyên dương a và b
'''

# Nhập 2 số nguyên dương a và b từ bàn phím
a = int(input("Nhập số nguyên dương a: "))
b = int(input("Nhập số nguyên dương b: "))

# Kiểm tra điều kiện đầu vào phải là số nguyên dương (> 0)
if a <= 0 or b <= 0:
    print("Vui lòng nhập hai số nguyên dương lớn hơn 0!")
else:
    # Gán giá trị ban đầu vào 2 biến phụ x, y để tính toán, bảo toàn giá trị gốc của a và b
    x = a
    y = b
    
    # Áp dụng thuật toán Euclid tìm ước chung lớn nhất (USCLN)
    # Lặp cho đến khi phần dư y bằng 0
    while y != 0:
        r = x % y   # r là phần dư của phép chia nguyên x cho y
        x = y       # gán số chia cũ thành số bị chia mới
        y = r       # gán phần dư mới thành số chia mới
        
    uscln = x       # Khi y = 0 thì x chính là USCLN
    
    # Tính bội chung nhỏ nhất (BSCNN) theo công thức: (a * b) // USCLN
    # Dùng toán tử // để chia lấy phần nguyên
    bscnn = (a * b) // uscln
    
    # In kết quả USCLN và BSCNN ra màn hình
    print(f"Ước số chung lớn nhất (USCLN) của {a} và {b} là: {uscln}")
    print(f"Bội số chung nhỏ nhất (BSCNN) của {a} và {b} là: {bscnn}")
