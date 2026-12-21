# Bài tập 5: Tính bình phương của các phần tử và sắp xếp giảm dần

danh_sach = [1, 5, 7, 8, 4, 6, 9, 0]

# Tính bình phương từng phần tử
binh_phuong = [x ** 2 for x in danh_sach]

# Sắp xếp giảm dần
binh_phuong.sort(reverse=True)

print("Bình phương của các phần tử:", binh_phuong)
print("Danh sách sau khi sắp xếp giảm dần:", binh_phuong)
