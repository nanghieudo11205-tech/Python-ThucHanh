'''
Name: Đỗ Năng Hiệu
Date: 27/09/2026
Mô tả yêu cầu: Viết chương trình tính tổng của 20 số 5 - 100
'''

# Khởi tạo biến `sum` bằng 0 để lưu tổng các số cần tính.
sum = 0

# range(5, 101, 5) tạo các số: 5, 10, 15, ..., 100.
# Giá trị cuối là 101 để số 100 vẫn được lấy;
# bước nhảy 5 giúp mỗi lần lặp i tăng thêm 5.
for i in range(5, 101, 5):
    # Cộng giá trị hiện tại của i vào biến tổng.
    sum += i

# In kết quả tổng của 20 số từ 5 đến 100.
print("Tổng của 20 số từ 5 đến 100 là: ", sum)
