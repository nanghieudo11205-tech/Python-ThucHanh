'''
Name: Đỗ Năng Hiệu
Date: 27/09/2026
Mô tả yêu cầu: Viết chương trình tính tổng của 50 số chẵn bắt đầu từ 2
'''

# Khởi tạo biến `sum` để lưu tổng các số chẵn.
sum = 0

# range(2, 101, 2) tạo 50 số chẵn: 2, 4, 6, ..., 100.
# Tham số thứ ba là 2 nên sau mỗi lần lặp, i tăng thêm 2.
for i in range(2, 101, 2):
    # Cộng số chẵn hiện tại vào tổng.
    sum += i

# Hiển thị kết quả tính được.
print("Tổng của 50 số chẵn bắt đầu từ 2 là:", sum)
