'''
Name: Đỗ Năng Hiệu
Date: 15/10/2026
Mô tả yêu cầu: 
Bài 39: Sử dụng ngôn ngữ lập trình Python. Viết chương trình dạng Menu chọn thực hiện các công việc sau (lưu ý mỗi công việc được thực hiện trên một hàm):
❖ Nhập một số nguyên N (0 < N < 50) và các phần tử của mảng.
❖ Tìm số lớn nhất trong mảng.
❖ Tìm số nhỏ nhất trong mảng.
❖ Tìm số dương chẵn lớn nhất trong mảng.
❖ Tìm số âm lẻ nhỏ nhất trong mảng.
❖ Tính tổng mảng.
❖ Tính trung bình cộng các phần tử mảng.
❖ Sắp xếp mảng theo trật tự tăng dần.
❖ Sắp xếp mảng theo trật tự giảm dần.
'''

def nhap_mang():
    """Hàm nhập số nguyên N (0 < N < 50) và các phần tử nguyên của mảng"""
    while True:
        try:
            n = int(input("Nhập số nguyên N (0 < N < 50): "))
            if 0 < n < 50:
                break
            print(">> N phải thỏa mãn điều kiện 0 < N < 50! Vui lòng nhập lại.")
        except ValueError:
            print(">> Đầu vào không hợp lệ! Vui lòng nhập một số nguyên.")

    mang = []
    print(f"--- Tiến hành nhập {n} phần tử cho mảng ---")
    for i in range(n):
        while True:
            try:
                phan_tu = int(input(f"Nhập phần tử a[{i}]: "))
                mang.append(phan_tu)
                break
            except ValueError:
                print(">> Giá trị không hợp lệ! Vui lòng nhập số nguyên.")
    print(">> Đã nhập mảng thành công!")
    return mang


def in_mang(mang):
    """Hàm in các phần tử hiện tại của mảng"""
    if not mang:
        print(">> Mảng hiện đang rỗng. Vui lòng chọn chức năng 1 để nhập mảng!")
    else:
        print("Mảng hiện tại:", mang)


def tim_so_lon_nhat(mang):
    """Hàm tìm số lớn nhất trong mảng"""
    return max(mang)


def tim_so_nho_nhat(mang):
    """Hàm tìm số nhỏ nhất trong mảng"""
    return min(mang)


def tim_duong_chan_lon_nhat(mang):
    """Hàm tìm số dương chẵn lớn nhất trong mảng"""
    cac_so_duong_chan = [x for x in mang if x > 0 and x % 2 == 0]
    if cac_so_duong_chan:
        return max(cac_so_duong_chan)
    return None


def tim_am_le_nho_nhat(mang):
    """Hàm tìm số âm lẻ nhỏ nhất trong mảng"""
    cac_so_am_le = [x for x in mang if x < 0 and x % 2 != 0]
    if cac_so_am_le:
        return min(cac_so_am_le)
    return None


def tinh_tong_mang(mang):
    """Hàm tính tổng các phần tử trong mảng"""
    return sum(mang)


def tinh_trung_binh_cong(mang):
    """Hàm tính trung bình cộng các phần tử trong mảng"""
    return sum(mang) / len(mang)


def sap_xep_tang_dan(mang):
    """Hàm sắp xếp mảng theo thứ tự tăng dần (trả về danh sách mới)"""
    return sorted(mang)


def sap_xep_giam_dan(mang):
    """Hàm sắp xếp mảng theo thứ tự giảm dần (trả về danh sách mới)"""
    return sorted(mang, reverse=True)


def hien_thi_menu():
    """Hàm hiển thị bảng menu các chức năng"""
    print("\n" + "=" * 55)
    print(f"{'MENU CHƯƠNG TRÌNH XỬ LÝ MẢNG (BÀI 39)':^55}")
    print("=" * 55)
    print(" 1. Nhập một số nguyên N (0 < N < 50) và mảng số nguyên")
    print(" 2. Tìm số lớn nhất trong mảng")
    print(" 3. Tìm số nhỏ nhất trong mảng")
    print(" 4. Tìm số dương chẵn lớn nhất trong mảng")
    print(" 5. Tìm số âm lẻ nhỏ nhất trong mảng")
    print(" 6. Tính tổng mảng")
    print(" 7. Tính trung bình cộng các phần tử mảng")
    print(" 8. Sắp xếp mảng theo trật tự tăng dần")
    print(" 9. Sắp xếp mảng theo trật tự giảm dần")
    print(" 10. Xem lại mảng hiện tại")
    print(" 0. Thoát chương trình")
    print("=" * 55)


def main():
    mang = []
    while True:
        hien_thi_menu()
        lua_chon = input("Vui lòng nhập lựa chọn của bạn (0 - 10): ").strip()

        if lua_chon == "1":
            mang = nhap_mang()
            in_mang(mang)

        elif lua_chon in ["2", "3", "4", "5", "6", "7", "8", "9", "10"] and not mang:
            print(">> CẢNH BÁO: Bạn chưa nhập mảng! Vui lòng chọn chức năng 1 trước.")

        elif lua_chon == "2":
            in_mang(mang)
            max_val = tim_so_lon_nhat(mang)
            print(f">> Số lớn nhất trong mảng là: {max_val}")

        elif lua_chon == "3":
            in_mang(mang)
            min_val = tim_so_nho_nhat(mang)
            print(f">> Số nhỏ nhất trong mảng là: {min_val}")

        elif lua_chon == "4":
            in_mang(mang)
            kq = tim_duong_chan_lon_nhat(mang)
            if kq is not None:
                print(f">> Số dương chẵn lớn nhất trong mảng là: {kq}")
            else:
                print(">> Thông báo: Mảng không có phần tử dương chẵn nào.")

        elif lua_chon == "5":
            in_mang(mang)
            kq = tim_am_le_nho_nhat(mang)
            if kq is not None:
                print(f">> Số âm lẻ nhỏ nhất trong mảng là: {kq}")
            else:
                print(">> Thông báo: Mảng không có phần tử âm lẻ nào.")

        elif lua_chon == "6":
            in_mang(mang)
            tong = tinh_tong_mang(mang)
            print(f">> Tổng các phần tử trong mảng là: {tong}")

        elif lua_chon == "7":
            in_mang(mang)
            tbc = tinh_trung_binh_cong(mang)
            print(f">> Trung bình cộng các phần tử mảng là: {tbc:.2f}")

        elif lua_chon == "8":
            in_mang(mang)
            mang_tang = sap_xep_tang_dan(mang)
            print(f">> Mảng sau khi sắp xếp tăng dần: {mang_tang}")

        elif lua_chon == "9":
            in_mang(mang)
            mang_giam = sap_xep_giam_dan(mang)
            print(f">> Mảng sau khi sắp xếp giảm dần: {mang_giam}")

        elif lua_chon == "10":
            in_mang(mang)

        elif lua_chon == "0":
            print(">> Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
            break

        else:
            print(">> Lựa chọn không hợp lệ! Vui lòng chọn từ 0 đến 10.")


if __name__ == "__main__":
    main()
