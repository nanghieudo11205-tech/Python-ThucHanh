'''
Name: Đỗ Năng Hiệu
Date: 29/09/2026
Mô tả yêu cầu: Viết chương trình in ra 10 số đầu tiên của dãy Fibonacci.
'''

# Hai số đầu tiên của dãy Fibonacci.
a = 0
b = 1

print("10 số đầu tiên của dãy Fibonacci là:")

# Lặp 10 lần để in 10 số của dãy.
for i in range(10):
    # In số hiện tại; end=" " giúp các số nằm trên cùng một dòng.
    print(a, end=" ")

    # Cập nhật hai số tiếp theo: số mới bằng tổng của hai số trước đó.
    a, b = b, a + b

# Xuống dòng sau khi in xong dãy số.
print()

