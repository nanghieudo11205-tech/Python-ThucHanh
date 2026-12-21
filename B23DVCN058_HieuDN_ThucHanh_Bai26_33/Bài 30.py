'''
Name: Đỗ Năng Hiệu
Date: 4/10/2026
Mô tả yêu cầu: Vẽ hình chữ nhật rỗng bằng các dấu * với chiều dài và chiều rộng
'''

# Nhập chiều dài (số cột) và chiều rộng (số dòng) của hình chữ nhật
dai = int(input("Nhập chiều dài hình chữ nhật (số cột): "))
rong = int(input("Nhập chiều rộng hình chữ nhật (số dòng): "))

# Kiểm tra điều kiện kích thước phải lớn hơn 0
if dai <= 0 or rong <= 0:
    print("Kích thước phải là số nguyên dương!")
else:
    # Duyệt qua từng dòng i từ 1 đến rong
    for i in range(1, rong + 1):
        # Nếu là dòng đầu tiên (i == 1) hoặc dòng cuối cùng (i == rong): in toàn bộ dấu *
        if i == 1 or i == rong:
            print("*" * dai)
        else:
            # Nếu là dòng ở giữa: in dấu * ở đầu, khoảng trắng ở giữa (dai - 2), và dấu * ở cuối
            if dai == 1:
                print("*")
            else:
                print("*" + " " * (dai - 2) + "*")
