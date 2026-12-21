'''
Name: Đỗ Năng Hiệu
Date: 27/09/2026
Mô tả yêu cầu: Viết chương trình tổng của 50 số 100 - 51
'''

# Khởi tạo biến `sum` bằng 0 để lưu tổng các số.
sum = 0

# Duyệt các số từ 100 giảm dần đến 51.
# range(100, 50, -1) bắt đầu tại 100, giảm 1 đơn vị mỗi lần
# và dừng trước 50, nên số cuối cùng được cộng là 51.
for i in range(100, 50, -1):
    # Cộng số hiện tại vào biến lưu tổng.
    sum += i

# Hiển thị kết quả sau khi cộng các số từ 100 đến 51.
print("Tổng của các số từ 100 đến 51 là:", sum)
