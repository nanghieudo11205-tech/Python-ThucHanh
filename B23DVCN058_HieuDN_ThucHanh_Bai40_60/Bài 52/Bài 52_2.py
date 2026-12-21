'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình xây dựng hàm find_max(a, b, c) nhận ba tham số.
'''

# === PHẦN 2: Xây dựng hàm find_max(a, b, c) nhận ba tham số ===

def find_max(a, b, c):
    """
    Hàm nhận vào ba tham số a, b, c là các số thực và trả về số lớn nhất.
    """
    # Gán giá trị lớn nhất tạm thời max_val bằng tham số a (kỹ thuật đặt lính canh)
    max_val = a
    
    # So sánh b với max_val, nếu b lớn hơn thì cập nhật max_val bằng b
    if b > max_val:
        max_val = b
        
    # So sánh c với max_val, nếu c lớn hơn thì cập nhật max_val bằng c
    if c > max_val:
        max_val = c
        
    # Trả về giá trị lớn nhất tìm được trong ba số
    return max_val

# Chạy thử nghiệm nhanh hàm với ba số cụ thể
print("find_max(10, 25, 18) =", find_max(10, 25, 18))
