'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Kiểm tra xem ký tự ch là nguyên âm, phụ âm, ký số (ký tự số) hay ký tự khác.
'''
# Nhập một ký tự ch từ bàn phím
ch = input("Nhập một ký tự: ")

# Chuyển ký tự về chữ thường để không phân biệt hoa/thường khi so sánh
# (vi dụ 'A' và 'a' đều được coi là nguyên âm)
ch_thuong = ch.lower()

# Danh sách các nguyên âm để kiểm tra ch có thuộc nhóm này không
nguyen_am = "aeiou"

if ch.isdigit():
    # isdigit() kiểm tra ch có phải là ký tự số ('0'-'9') không
    print(f"'{ch}' là KÝ SỐ (chữ số).")

elif ch_thuong in nguyen_am:
    # Kiểm tra ch (đã chuyển thường) có nằm trong chuỗi nguyên âm không
    print(f"'{ch}' là NGUYÊN ÂM.")

elif ch_thuong.isalpha():
    # isalpha() kiểm tra ch có phải là chữ cái không (a-z, A-Z)
    # Nếu là chữ cái nhưng không phải nguyên âm thì chắc chắn là phụ âm
    print(f"'{ch}' là PHỤ ÂM.")

else:
    # Các trường hợp còn lại: ký tự đặc biệt, khoảng trắng, dấu câu, v.v.
    print(f"'{ch}' là KÝ TỰ KHÁC (không phải chữ cái hay chữ số).")