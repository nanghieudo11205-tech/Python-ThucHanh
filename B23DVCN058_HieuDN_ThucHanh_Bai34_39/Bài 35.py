'''
Name: Đỗ Năng Hiệu
Date: 15/10/2026
Mô tả yêu cầu: Viết chương trình nhập vào một số nguyên dương n (n<=100). 
Hãy in ra bảng số có n dòng, mỗi dòng in n số nguyên liên tiếp, dòng thứ i bắt đầu từ số i.
'''
# Khai báo hàm tạo bảng số
def tao_bang_so(n):
    ket_qua = []
    for i in range(1, n + 1):  # Tạo từng dòng
        dong = str(i)           # Mỗi dòng bắt đầu bằng số i
        for j in range(i + 1, i + n):  # Tạo các số còn lại trong dòng
            dong += " " + str(j)
        ket_qua.append(dong)  # Lưu dòng vừa tạo
    return "\n".join(ket_qua)

# Nhập số nguyên dương n
n = int(input("Nhập vào số nguyên dương n (n <= 100): "))

# Gọi và print kết quả của hàm đã sử dụng
print(tao_bang_so(n))