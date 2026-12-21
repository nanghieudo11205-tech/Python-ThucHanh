'''
Name: Đỗ Năng Hiệu
Date: 4/10/2026
Mô tả yêu cầu: Tính dân số của một thành phố sau 10 năm nữa, biết dân số ban đầu: 6.000.000 người, tỉ lệ tăng dân số hàng năm: 1.8% = 0.018
'''

# Khai báo các biến hằng số theo đề bài
dan_so_ban_dau = 6000000     # Dân số ban đầu: 6 triệu người
ti_le_tang = 0.018           # Tỉ lệ tăng mỗi năm là 1.8% = 1.8 / 100
so_nam = 10                  # Thời gian dự tính: 10 năm

# Sử dụng vòng lặp for tính dân số tăng dần qua từng năm
dan_so_hien_tai = dan_so_ban_dau
for nam in range(1, so_nam + 1):
    # Mỗi năm, dân số mới = dân số cũ + phần tăng thêm (dân số cũ * 1.8%)
    dan_so_hien_tai = dan_so_hien_tai * (1 + ti_le_tang)

# Làm tròn kết quả về số nguyên vì số người không thể là số lẻ thập phân
dan_so_cuoi = round(dan_so_hien_tai)

# In kết quả sau 10 năm ra màn hình, định dạng có dấu phân cách hàng nghìn cho dễ đọc
print(f"Dân số ban đầu: {dan_so_ban_dau:,} người")
print(f"Tỉ lệ tăng dân số: {ti_le_tang * 100}%/năm")
print(f"Dân số sau {so_nam} năm dự kiến là: {dan_so_cuoi:,} người")
