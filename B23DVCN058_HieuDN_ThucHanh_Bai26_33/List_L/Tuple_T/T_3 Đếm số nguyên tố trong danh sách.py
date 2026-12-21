# Bài tập 3: Đếm số nguyên tố có trong danh sách

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

numbers = [1, 2, 3, 4, 5, 7, 8, 11, 13, 17, 18, 19]

count = sum(1 for x in numbers if is_prime(x))

print("Số lượng số nguyên tố trong danh sách là:", count)
