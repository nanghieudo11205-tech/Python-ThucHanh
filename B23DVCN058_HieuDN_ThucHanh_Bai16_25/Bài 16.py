'''
Name: Đỗ Năng Hiệu
Date: 27/09/2026
Mô tả yêu cầu: Viết chương trình tính tổng của 50 số 1-50
'''
# Khởi tạo biến `sum` bằng 0 để lưu tổng các số.
sum = 0

# Duyệt lần lượt các số nguyên từ 1 đến 50.
# Hàm range(1, 51) tạo dãy bắt đầu từ 1 và kết thúc ở 50

for i in range(1, 51):
    # Cộng số hiện tại vào biến lưu tổng.
    sum += i

# In ra màn hình tổng sau khi đã cộng tất cả các số từ 1 đến 50.
print("Tổng của các số từ 1 đến 50 là:", sum)
