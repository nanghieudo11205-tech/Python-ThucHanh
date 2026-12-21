'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Nhập số N từ bàn phím, yêu cầu nhập lại cho đến khi thỏa điều kiện 0 < N < 100
'''
while True:
    N = int(input("Nhập số N (0 < N < 100): "))  # nhập N và chuyển sang kiểu số nguyên

    if 0 < N < 100:      # kiểm tra N có nằm trong khoảng (0, 100) không
        break            # nếu thỏa điều kiện thì thoát khỏi vòng lặp

    print("N không hợp lệ, vui lòng nhập lại!")  # nếu chưa thỏa thì báo lỗi và lặp lại

print(f"Bạn đã nhập N = {N} hợp lệ.")