'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số nguyên dương n từ bàn phím (n >= 1) và in ra tam giác số theo quy luật.
'''

# === PHẦN 1: Nhập một số nguyên dương n từ bàn phím (n >= 1) ===
print("Input:")

while True:
    n = int(input("Enter n: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập số nguyên dương n >= 1.")

# === PHẦN 2: In ra tam giác số theo quy luật ===
# - Dòng đầu tiên (i = 1): chỉ in số 1.
# - Dòng thứ i: in các số nguyên liên tiếp từ 1 đến i.
# - Dòng cuối cùng (i = n): in các số từ 1 đến n.

print("Output:")
# Vòng lặp ngoài duyệt từng dòng từ dòng 1 đến dòng n (range(1, n + 1))
for i in range(1, n + 1):
    # Vòng lặp trong in các số từ 1 đến i trên dòng hiện tại
    for j in range(1, i + 1):
        # Nếu j là số cuối cùng của dòng (j == i), in số và tự động xuống dòng mới
        if j == i:
            print(j)
        # Nếu chưa phải số cuối cùng, in số kèm khoảng trắng phía sau (end=" ") trên cùng một hàng
        else:
            print(j, end=" ")
