# Bài tập 2: Hoán đổi phần tử đầu và cuối của danh sách

danh_sach = [1, 5, 7, 8, 4, 6, 9, 0]

if len(danh_sach) >= 2:
    danh_sach[0], danh_sach[-1] = danh_sach[-1], danh_sach[0]
    print("Danh sách sau khi đổi chỗ phần tử đầu và cuối:", danh_sach)
else:
    print("Danh sách phải có ít nhất 2 phần tử.")
