'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Xây dựng hàm find_max(a, b, c) và trả về số lớn nhất trong ba số.
'''

# === PHẦN 2 & 3: Xây dựng hàm find_max(a, b, c) trả về số lớn nhất ===

def find_max(a, b, c):
    """
    Hàm nhận ba số thực a, b, c và trả về số lớn nhất bằng câu lệnh return.
    """
    # Khởi tạo giá trị lớn nhất ban đầu bằng a
    max_val = a
    
    # Kiểm tra nếu số thứ hai lớn hơn giá trị max hiện tại
    if b > max_val:
        max_val = b
        
    # Kiểm tra nếu số thứ ba lớn hơn giá trị max hiện tại
    if c > max_val:
        max_val = c
        
    # Trả về giá trị lớn nhất tuyệt đối trong 3 số
    return max_val

# Khởi tạo 3 biến số thực để kiểm thử hàm
x, y, z = 12.5, 25.8, 18.2
# Gọi hàm find_max và in kết quả tìm được
print(f"Số lớn nhất trong ba số {x}, {y}, {z} là: {find_max(x, y, z)}")
