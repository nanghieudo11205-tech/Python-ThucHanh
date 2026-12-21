'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập chuỗi text, ký tự ch, đếm số lần xuất hiện của ch trong text và hiển thị kết quả ra màn hình.
'''

# === PHẦN 1: Nhập một chuỗi ký tự text ===

print("Input:")
text = input("Enter a string: ")

# === PHẦN 2: Nhập một ký tự cần tìm ch ===
ch = input("Enter a character: ")

# === PHẦN 3: Đếm số lần ký tự ch xuất hiện trong chuỗi ===
count = 0  # Biến đếm số lần xuất hiện

# Duyệt từng ký tự char trong chuỗi text
for char in text:
    # So sánh ký tự trong chuỗi với ký tự ch cần tìm
    if char == ch:
        count += 1

# === PHẦN 4: Hiển thị kết quả theo định dạng mẫu ===

print("Output:")
print(f"Character '{ch}' appears {count} times.")
