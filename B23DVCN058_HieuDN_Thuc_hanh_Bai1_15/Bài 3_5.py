'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: N có phải số chính phương không? In thông báo ra màn hình.
'''
# Nhap du lieu
n = int(input("Nhap so n (nguyen): "))
 
# So chinh phuong chi co the la so khong am, neu N < 0 thi chac chan

if n < 0:
    print(f"{n} la so am nen KHONG PHAI la so chinh phuong.")
else:
    # N ** 0.5 tinh can bac hai cua N (vi du 16 ** 0.5 = 4.0)
    # int(...) cat bo phan thap phan de lay phan nguyen cua can bac hai
    can_bac_hai = int(n ** 0.5)
 
    # Do phep tinh can bac hai bang so thuc co the co sai so nho
    # (vi du can(16) co the tra ve 3.9999999 thay vi 4.0), nen can
    # kiem tra ca can_bac_hai va can_bac_hai + 1 de dam bao chinh xac
    if can_bac_hai * can_bac_hai == n or (can_bac_hai + 1) * (can_bac_hai + 1) == n:
        # Neu binh phuong cua phan nguyen can bac hai bang dung N
        # thi N la so chinh phuong
        print(f"{n} LA so chinh phuong.")
    else:
        print(f"{n} KHONG PHAI la so chinh phuong.")