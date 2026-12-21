'''
Name: Đỗ Năng Hiệu
Date: 27/09/2026
Mô tả yêu cầu: Viết chương trình tính tổng của 50 số lẻ bắt đầu từ 1
'''
# Chương trình tính tổng của 50 số lẻ bắt đầu từ 1.

# Khởi tạo biến `sum` bằng 0 để lưu kết quả.
sum = 0

# range(1, 100, 2) tạo 50 số lẻ: 1, 3, 5, ..., 99.
# Tham số thứ ba là 2 nên sau mỗi lần lặp, i tăng thêm 2.
for i in range(1, 100, 2):
    # Cộng số lẻ hiện tại vào tổng.
    sum += i

# In tổng của 50 số lẻ ra màn hình.
print("Tổng của 50 số lẻ bắt đầu từ 1 là:", sum)
