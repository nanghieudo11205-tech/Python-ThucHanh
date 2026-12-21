'''
Name: Đỗ Năng Hiệu
Date: 4/10/2026
Mô tả yêu cầu: Vẽ tam giác cân rỗng bằng các dấu * với chiều cao h nhập từ bàn phím
'''

# Nhập chiều cao của tam giác cân từ bàn phím
h = int(input("Nhập chiều cao tam giác cân h: "))

# Kiểm tra chiều cao phải lớn hơn 0
if h <= 0:
    print("Chiều cao phải là số nguyên dương!")
else:
    # Duyệt từng dòng i từ dòng 1 đến dòng h
    for i in range(1, h + 1):
        if i == 1:
            # Dòng 1 (đỉnh tam giác): in (h - 1) khoảng trắng rồi in 1 dấu *
            print(" " * (h - i) + "*")
        elif i == h:
            # Dòng cuối cùng (đáy tam giác): in liên tiếp (2 * h - 1) dấu *
            print("*" * (2 * h - 1))
        else:
            # Các dòng thân tam giác: gồm khoảng trắng thụt lề, dấu *, khoảng trắng rỗng ở giữa, và dấu *
            spaces_outside = " " * (h - i)       # Khoảng trắng bên ngoài để tạo độ nghiêng cân xứng
            spaces_inside = " " * (2 * i - 3)     # Khoảng trắng bên trong tạo khoảng rỗng (bằng 2*i - 3)
            print(spaces_outside + "*" + spaces_inside + "*")
