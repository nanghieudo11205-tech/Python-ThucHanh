'''
Name: Đỗ Năng Hiệu
Date: 13/9/2026
Mô tả yêu cầu: Nếu 0<N<1000 thì kiểm tra xem N có phải số đặc biệt không? (số đặc biệt là 
số nguyên có tổng lập phương của các ký số bằng chính nó
'''

# Nhap N tu ban phim duoi dang so nguyen
n = int(input("Nhap so n (nguyen): "))
 
# Chi kiem tra so dac biet khi N nam trong khoang (0, 1000),
# tuc la N phai lon hon 0 VA nho hon 1000
if 0 < n < 1000:
    # Bien tong dung de cong don tong lap phuong cac chu so, khoi tao = 0
    tong = 0
 
    # Bien tam de xu ly, khong lam thay doi gia tri N ban dau
    temp = n
 
    # Vong lap chay den khi temp bang 0 (da tach het cac chu so)
    while temp > 0:
        # temp % 10: lay chu so cuoi cung cua temp
        # (vi du 153 % 10 = 3, lay ra chu so hang don vi)
        chu_so = temp % 10
 
        # Cong lap phuong (mu 3) cua chu so vua lay duoc vao tong
        tong += chu_so ** 3
 
        # temp // 10: chia nguyen cho 10 de bo chu so cuoi cung di
        # (vi du 153 // 10 = 15, chuan bi lay chu so tiep theo)
        temp //= 10
 
    # So sanh tong lap phuong cac chu so voi N ban dau
    if tong == n:
        # Neu bang nhau -> n la so dac biet
        print(f"{n} LA so dac biet (tong lap phuong cac chu so bang chinh no).")
    else:
        # Neu khac nhau -> N khong phai so dac biet
        print(f"{n} KHONG PHAI la so dac biet.")
else:
    # N khong thuoc khoang (0, 1000) nen khong thuc hien kiem tra
    print(f"{n} khong thuoc khoang (0, 1000) nen khong kiem tra so dac biet.")
