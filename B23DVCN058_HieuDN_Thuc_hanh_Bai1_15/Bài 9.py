'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Kiểm tra 3 số a,b,c có thỏa mãn là 3 cạnh của một tam giác hay không
'''
# Nhập 3 số a, b, c từ bàn phím (độ dài 3 cạnh)
a = float(input("Nhập cạnh a: "))
b = float(input("Nhập cạnh b: "))
c = float(input("Nhập cạnh c: "))

# Điều kiện để a, b, c là 3 cạnh của một tam giác:
# tổng 2 cạnh bất kỳ phải LỚN HƠN cạnh còn lại (bất đẳng thức tam giác)
if a + b > c and a + c > b and b + c > a:
    # Nếu thỏa điều kiện, a, b, c tạo thành 1 tam giác hợp lệ
    print("a, b, c LÀ 3 cạnh của một tam giác.")

    # ----- Kiểm tra tam giác cân -----
    # Tam giác cân khi có ít nhất 2 cạnh bằng nhau
    if a == b or b == c or a == c:
        print("=> Đây LÀ tam giác cân.")
    else:
        print("=> Đây KHÔNG PHẢI tam giác cân.")

    # ----- Kiểm tra tam giác đều -----
    # Tam giác đều khi cả 3 cạnh đều bằng nhau
    if a == b and b == c:
        print("=> Đây LÀ tam giác đều.")
    else:
        print("=> Đây KHÔNG PHẢI tam giác đều.")

    # ----- Kiểm tra tam giác vuông -----
    # Áp dụng định lý Pytago: bình phương cạnh lớn nhất
    # bằng tổng bình phương 2 cạnh còn lại
    # Vì không biết trước cạnh nào lớn nhất, nên kiểm tra cả 3 trường hợp
    la_vuong = False   # Biến cờ (flag) để đánh dấu có phải tam giác vuông không

    if abs(a**2 - (b**2 + c**2)) < 1e-9:
        # 1e-9 là sai số rất nhỏ, dùng để so sánh số thực an toàn
        # thay vì dùng dấu == (vì phép tính số thực dễ bị lệch một chút)
        la_vuong = True
    elif abs(b**2 - (a**2 + c**2)) < 1e-9:
        la_vuong = True
    elif abs(c**2 - (a**2 + b**2)) < 1e-9:
        la_vuong = True

    if la_vuong:
        print("=> Đây LÀ tam giác vuông.")
    else:
        print("=> Đây KHÔNG PHẢI tam giác vuông.")

    # ----- Kiểm tra tam giác vuông cân -----
    # Tam giác vuông cân khi vừa là tam giác vuông, vừa là tam giác cân
    la_can = (a == b or b == c or a == c)

    if la_vuong and la_can:
        print("=> Đây LÀ tam giác vuông cân.")
    else:
        print("=> Đây KHÔNG PHẢI tam giác vuông cân.")

else:
    # Nếu không thỏa bất đẳng thức tam giác thì không cần kiểm tra thêm gì nữa
    print("a, b, c KHÔNG PHẢI là 3 cạnh của một tam giác.")