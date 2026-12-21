'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập ba số thực a, b, c, gọi hàm find_max(a, b, c) và hiển thị số lớn nhất ra màn hình.
'''

# === PHẦN 2 + 3: Xây dựng hàm find_max(a, b, c) ===

def find_max(a, b, c):
    """
    Hàm nhận vào ba số thực a, b, c và trả về số có giá trị lớn nhất.
    """
    # Khởi tạo giá trị lớn nhất tạm thời bằng số đầu tiên a
    max_val = a
    # So sánh nếu b lớn hơn max_val thì cập nhật
    if b > max_val:
        max_val = b
    # So sánh nếu c lớn hơn max_val thì cập nhật
    if c > max_val:
        max_val = c
    # Trả về kết quả lớn nhất
    return max_val

# === PHẦN 1 + 4: Chương trình chính ===
print("Input:")

# 1. Nhập ba số thực a, b, c từ bàn phím
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

# 4. Gọi hàm find_max(a, b, c) và lưu kết quả trả về vào biến max_number
max_number = find_max(a, b, c)

print()
print("Output:")
# Hiển thị số lớn nhất theo đúng định dạng yêu cầu
print(f"Maximum number: {max_number}")
