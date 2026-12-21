'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Viết chương trình giải phương trình trùng phương ax^4 + bx^2 + c = 0
'''
import math

# Nhập hệ số a, b, c
a = float(input("Nhập a: "))
b = float(input("Nhập b: "))
c = float(input("Nhập c: "))

# Ý tưởng: đặt t = x^2 (điều kiện t >= 0), phương trình trở thành:
# a*t^2 + b*t + c = 0 (phương trình bậc 2 theo t)
if a == 0:
    print("a = 0, không phải phương trình trùng phương bậc 4 thực sự.")
else:
    delta = b**2 - 4*a*c   # Tính delta cho phương trình bậc 2 theo t

    if delta < 0:
        # Không có nghiệm t thực -> không có nghiệm x thực
        print("Phương trình VÔ NGHIỆM.")
    else:
        # Tính 2 nghiệm t1, t2 (có thể trùng nhau nếu delta = 0)
        t1 = (-b + math.sqrt(delta)) / (2*a)
        t2 = (-b - math.sqrt(delta)) / (2*a)

        nghiem_x = []   # Danh sách chứa các nghiệm x tìm được

        # Chỉ nhận t >= 0 vì t = x^2 không thể âm
        for t in (t1, t2):
            if t > 0:
                # t > 0 -> x = ±căn(t), có 2 nghiệm x đối nhau
                nghiem_x.append(math.sqrt(t))
                nghiem_x.append(-math.sqrt(t))
            elif t == 0:
                # t = 0 -> x = 0 (chỉ 1 nghiệm, không nhân đôi)
                nghiem_x.append(0)
            # t < 0 thì bỏ qua vì không có x thực tương ứng

        if nghiem_x:
            # Loại bỏ giá trị trùng lặp (nếu t1 = t2) bằng set(), rồi sắp xếp lại
            nghiem_x = sorted(set(nghiem_x))
            print(f"Phương trình có các nghiệm: {nghiem_x}")
        else:
            print("Phương trình VÔ NGHIỆM (không có nghiệm x thực).")