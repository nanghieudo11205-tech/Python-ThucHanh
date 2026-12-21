'''
Name: Đỗ Năng Hiệu
Date: 15/10/2026
Mô tả yêu cầu: Viết chương trình giải bài toán cổ điển sau:
    Vừa gà vừa chó
    Bó lại cho tròn,
    Ba mươi sáu con
    100 chân chẵn
    Hỏi có bao nhiêu gà, bao nhiêu chó
'''

def giai_bai_toan_ga_cho():
    tong_so_con = 36
    tong_so_chan = 100

    # Duyệt số lượng gà từ 0 đến 36
    for ga in range(tong_so_con + 1):
        cho = tong_so_con - ga
        if 2 * ga + 4 * cho == tong_so_chan:
            return f"Số con gà: {ga}, Số con chó: {cho}"

# Gọi và print kết quả của hàm đã sử dụng
print(giai_bai_toan_ga_cho())