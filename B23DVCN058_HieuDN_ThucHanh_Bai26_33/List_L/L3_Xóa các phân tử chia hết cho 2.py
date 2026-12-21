# Bài tập 3: Xóa các phần tử chia hết cho 2 trong danh sách

danh_sach = [1, 5, 7, 8, 4, 6, 9, 0]

# Giữ lại các phần tử không chia hết cho 2
ket_qua = [x for x in danh_sach if x % 2 != 0]

print(ket_qua)
