'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Viết chương trình bậc nhất ax + b = 0
'''
# Nhập hệ số a, b của phương trình ax + b = 0
a = float(input("Nhập a: "))
b = float(input("Nhập b: "))

if a == 0:
    # Trường hợp a = 0, phương trình trở thành: 0*x + b = 0 -> b = 0
    if b == 0:
        # 0 = 0 luôn đúng với mọi x -> vô số nghiệm
        print("Phương trình có VÔ SỐ NGHIỆM.")
    else:
        # b khác 0 -> phương trình 0 = b (vô lý) -> vô nghiệm
        print("Phương trình VÔ NGHIỆM.")
else:
    # a khác 0 -> phương trình có nghiệm duy nhất x = -b/a
    x = -b / a
    print(f"Phương trình có nghiệm duy nhất: x = {x}")