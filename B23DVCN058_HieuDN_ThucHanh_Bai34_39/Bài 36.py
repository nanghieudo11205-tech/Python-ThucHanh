'''
Name: Đỗ Năng Hiệu
Date: 15/10/2026
Mô tả yêu cầu: Viết một chương trình cho phép nhập các số nguyên cho đến khi nhập vào 'done'. 
Khi nhập vào 'done' thì sẽ in ra số lớn nhất và nhỏ nhất đã từng nhập. Hãy sử dụng khối try/except để đưa ra thông báo lỗi
nếu người dùng nhập vào bất kỳ giá trị nào mà không phải số nguyên hay 'done'.
'''

def tim_max_min():
    numbers = []
    while True:
        s = input("Nhập số: ").strip()
        if s == 'done':
            break
        try:
            val = int(s)
            numbers.append(val)
        except ValueError:
            print("Đầu vào không hợp lệ")

    if numbers:
        return f"Tối đa là {max(numbers)}\nTối thiểu là {min(numbers)}"
    return "Không có số hợp lệ nào được nhập."

# Gọi và print kết quả của hàm đã sử dụng
print(tim_max_min())