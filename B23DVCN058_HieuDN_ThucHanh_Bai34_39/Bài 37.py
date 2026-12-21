'''
Name: Đỗ Năng Hiệu
Date: 15/10/2026
Mô tả yêu cầu: Nhập từ bàn phím tuổi cha và con (tuổi cha hơn tuổi con ít nhất là 25). 
Đưa ra màn hình bao nhiêu năm nữa thì tuổi cha gấp
đôi tuổi con.
'''

def tinh_so_nam_gap_doi(tuoi_cha, tuoi_con):
    # Sau x năm: (tuoi_cha + x) = 2 * (tuoi_con + x)
    # => x = tuoi_cha - 2 * tuoi_con
    so_nam = tuoi_cha - 2 * tuoi_con

    if so_nam > 0:
        return f"Sau {so_nam} năm nữa thì tuổi cha sẽ gấp đôi tuổi con."
    elif so_nam == 0:
        return "Hiện tại tuổi cha đã gấp đôi tuổi con."
    else:
        return f"Tuổi cha đã gấp đôi tuổi con từ {-so_nam} năm trước."

# Nhập dữ liệu
while True:
    tuoi_cha = int(input("Nhập tuổi cha: "))
    tuoi_con = int(input("Nhập tuổi con: "))
    if tuoi_con > 0 and (tuoi_cha - tuoi_con >= 25):
        break
    print("Tuổi con phải lớn hơn 0 và tuổi cha phải hơn con ít nhất 25 tuổi! Nhập lại.\n")

# Gọi và print hàm đã sử dụng
print(tinh_so_nam_gap_doi(tuoi_cha, tuoi_con))