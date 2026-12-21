# BÁO CÁO THỰC HÀNH LẬP TRÌNH PYTHON
## BẢNG ĐẶC TẢ VÀ BỘ TEST CASE KIỂM THỬ CHI TIẾT 60 BÀI TẬP

### THÔNG TIN SINH VIÊN
- **Họ và tên:** Đỗ Năng Hiệu
- **Mã sinh viên (MSSV):** B23DVCN058
- **Lớp:** VH11
- **Môn học:** Thực hành Lập trình Python
- **Tổng số bài thực hành:** 60 bài (Bao gồm đầy đủ các bài con, bài tập bổ trợ List, Tuple, Dictionary và File I/O)

---

## PHẦN 1: CẤU TRÚC RẼ NHÁNH, BIỂU THỨC VÀ KIỂU DỮ LIỆU CƠ BẢN (BÀI 1 – BÀI 15)

### Bài 1: In ra màn hình thông điệp chào mừng ngôn ngữ Python.
- **Tệp mã nguồn:** `Bài 1.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC01_01** | Normal | Không yêu cầu nhập | Chào mừng các bạn đến với ngôn ngữ Lập trình Python | Kiểm tra in đúng chuỗi ký tự theo chuẩn đề bài |

### Bài 2: Nhập lương và số giờ làm việc trong tháng. Xác định tiền thưởng: giờ >= 200: thưởng 20%; 100 <= giờ < 200: thưởng 10%; giờ < 100: không thưởng.
- **Tệp mã nguồn:** `Bài 2.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC02_01** | Normal (>= 200h) | Lương = 10000000<br>Giờ = 210 | Tiền thưởng: 2000000.0 (20%) | Kiểm tra mức thưởng 20% khi giờ làm việc vượt 200 |
| **TC02_02** | Boundary (= 200h) | Lương = 8000000<br>Giờ = 200 | Tiền thưởng: 1600000.0 (20%) | Kiểm tra điểm biên 200 giờ làm việc |
| **TC02_03** | Normal (100 - 199h) | Lương = 6000000<br>Giờ = 150 | Tiền thưởng: 600000.0 (10%) | Kiểm tra mức thưởng 10% trong khoảng 100-199h |
| **TC02_04** | Boundary (= 100h) | Lương = 5000000<br>Giờ = 100 | Tiền thưởng: 500000.0 (10%) | Kiểm tra điểm biên dưới 100 giờ của mức 10% |
| **TC02_05** | Normal (< 100h) | Lương = 5000000<br>Giờ = 80 | Tiền thưởng: 0 (Không có thưởng) | Kiểm tra trường hợp làm dưới 100 giờ không có thưởng |

### Bài 3.1: Kiểm tra số N nhập vào có phải là số nguyên hay không.
- **Tệp mã nguồn:** `Bài 3_1.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC03_1_01** | Normal (Số nguyên dương) | N = 15 | 15 là số nguyên | Kiểm tra số nguyên dương |
| **TC03_1_02** | Normal (Số nguyên âm) | N = -8 | -8 là số nguyên | Kiểm tra số nguyên âm |
| **TC03_1_03** | Boundary (Số 0) | N = 0 | 0 là số nguyên | Kiểm tra số 0 |
| **TC03_1_04** | Normal (Số thực) | N = 4.75 | 4.75 không phải là số nguyên | Kiểm tra số thập phân |

### Bài 3.2: Kiểm tra số N là số chẵn hay số lẻ.
- **Tệp mã nguồn:** `Bài 3_2.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC03_2_01** | Normal (Số chẵn) | N = 24 | 24 là số chẵn | Kiểm tra số chẵn dương |
| **TC03_2_02** | Normal (Số lẻ) | N = 17 | 17 là số lẻ | Kiểm tra số lẻ dương |
| **TC03_2_03** | Boundary (Số 0) | N = 0 | 0 là số chẵn | Kiểm tra số 0 là số chẵn |
| **TC03_2_04** | Normal (Số âm) | N = -9 | -9 là số lẻ | Kiểm tra số lẻ âm |

### Bài 3.3: Kiểm tra N có phải là số chẵn dương hay không.
- **Tệp mã nguồn:** `Bài 3_3.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC03_3_01** | Normal (Chẵn dương) | N = 12 | 12 là số chẵn dương | Thỏa cả 2 điều kiện > 0 và chia hết cho 2 |
| **TC03_3_02** | Boundary (Số 0) | N = 0 | 0 không phải là số chẵn dương | Kiểm tra điều kiện biên > 0 |
| **TC03_3_03** | Normal (Chẵn âm) | N = -4 | -4 không phải là số chẵn dương | Kiểm tra số chẵn nhưng âm |
| **TC03_3_04** | Normal (Lẻ dương) | N = 7 | 7 không phải là số chẵn dương | Kiểm tra số dương nhưng lẻ |

### Bài 3.4: Kiểm tra N có phải là số lẻ âm hay không.
- **Tệp mã nguồn:** `Bài 3_4.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC03_4_01** | Normal (Lẻ âm) | N = -15 | -15 là số lẻ âm | Thỏa cả 2 điều kiện < 0 và lẻ |
| **TC03_4_02** | Normal (Lẻ dương) | N = 15 | 15 không phải là số lẻ âm | Kiểm tra số lẻ nhưng dương |
| **TC03_4_03** | Normal (Chẵn âm) | N = -8 | -8 không phải là số lẻ âm | Kiểm tra số âm nhưng chẵn |
| **TC03_4_04** | Boundary (Số 0) | N = 0 | 0 không phải là số lẻ âm | Kiểm tra giá trị 0 |

### Bài 3.5: Kiểm tra N có phải là số chính phương hay không.
- **Tệp mã nguồn:** `Bài 3_5.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC03_5_01** | Normal (Chính phương) | N = 49 | 49 là số chính phương | Kiểm tra số chính phương dương 7^2 = 49 |
| **TC03_5_02** | Boundary (Số 0) | N = 0 | 0 là số chính phương | 0^2 = 0 là số chính phương |
| **TC03_5_03** | Boundary (Số 1) | N = 1 | 1 là số chính phương | 1^2 = 1 |
| **TC03_5_04** | Normal (Không CP) | N = 50 | 50 không phải là số chính phương | Kiểm tra số không chính phương |
| **TC03_5_05** | Invalid (Số âm) | N = -16 | -16 không phải là số chính phương | Số âm không có căn bậc hai thực |

### Bài 3.6: Nếu 0 < N < 1000, kiểm tra N có phải số đặc biệt (Armstrong 3 chữ số: tổng lập phương các chữ số bằng chính nó).
- **Tệp mã nguồn:** `Bài 3_6.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC03_6_01** | Normal (Số Armstrong) | N = 153 | 153 là số đặc biệt (1^3 + 5^3 + 3^3 = 153) | Kiểm tra số Armstrong 153 |
| **TC03_6_02** | Normal (Số Armstrong khác) | N = 370 | 370 là số đặc biệt (3^3 + 7^3 + 0^3 = 370) | Kiểm tra số Armstrong 370 |
| **TC03_6_03** | Normal (Không thỏa) | N = 123 | 123 không phải số đặc biệt | 1^3 + 2^3 + 3^3 = 36 != 123 |
| **TC03_6_04** | Invalid (N ngoài phạm vi) | N = 1200 | N không thỏa mãn 0 < N < 1000 | Kiểm tra điều kiện biên phạm vi nhập |

### Bài 4: Nhập hai số a, b và hoán đổi giá trị của chúng.
- **Tệp mã nguồn:** `Bài 4.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC04_01** | Normal (Số nguyên) | a = 5<br>b = 10 | Trước: a = 5, b = 10<br>Sau: a = 10, b = 5 | Hoán đổi hai số nguyên dương |
| **TC04_02** | Normal (Số âm) | a = -7<br>b = 3 | Trước: a = -7, b = 3<br>Sau: a = 3, b = -7 | Hoán đổi khi có số âm |
| **TC04_03** | Special (Hai số bằng nhau) | a = 8<br>b = 8 | Trước: a = 8, b = 8<br>Sau: a = 8, b = 8 | Kiểm tra tính bảo toàn khi hai số bằng nhau |

### Bài 5: Nhập 4 số a, b, c, d. Tìm Max, Min và in ra theo thứ tự tăng dần, giảm dần.
- **Tệp mã nguồn:** `Bài 5.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC05_01** | Normal | a = 3, b = 5, c = 2, d = 4 | Max = 5, Min = 2<br>Tăng dần: 2 3 4 5<br>Giảm dần: 5 4 3 2 | Kiểm tra đúng theo ví dụ đề bài |
| **TC05_02** | Normal (Có số âm) | a = -1, b = 4, c = -10, d = 0 | Max = 4, Min = -10<br>Tăng: -10 -1 0 4<br>Giảm: 4 0 -1 -10 | Kiểm tra mảng có số âm và 0 |
| **TC05_03** | Special (Các số trùng nhau) | a = 6, b = 6, c = 2, d = 6 | Max = 6, Min = 2<br>Tăng: 2 6 6 6<br>Giảm: 6 6 6 2 | Kiểm tra trùng lặp phần tử |

### Bài 6: Kiểm tra ký tự ch là nguyên âm, phụ âm, ký số hay ký tự khác.
- **Tệp mã nguồn:** `Bài 6.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC06_01** | Normal (Nguyên âm) | ch = 'u' | 'u' là nguyên âm | Kiểm tra nguyên âm thường |
| **TC06_02** | Normal (Nguyên âm hoa) | ch = 'A' | 'A' là nguyên âm | Kiểm tra không phân biệt hoa thường |
| **TC06_03** | Normal (Phụ âm) | ch = 'k' | 'k' là phụ âm | Kiểm tra phụ âm |
| **TC06_04** | Normal (Ký số) | ch = '7' | '7' là ký số | Kiểm tra ký tự chữ số |
| **TC06_05** | Special (Ký tự đặc biệt) | ch = '@' | '@' là ký tự khác | Kiểm tra ký tự đặc biệt |
| **TC06_06** | Special (Dấu cách) | ch = ' ' | ' ' là ký tự khác | Kiểm tra khoảng trắng |

### Bài 7: Nhập tháng và năm, xác định số ngày trong tháng. Tháng 2 cần xét năm nhuận.
- **Tệp mã nguồn:** `Bài 7.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC07_01** | Normal (Tháng 31 ngày) | Tháng = 1, Năm = 2024 | Tháng 1 năm 2024 có 31 ngày | Kiểm tra tháng có 31 ngày |
| **TC07_02** | Normal (Tháng 30 ngày) | Tháng = 4, Năm = 2023 | Tháng 4 năm 2023 có 30 ngày | Kiểm tra tháng có 30 ngày |
| **TC07_03** | Boundary (Tháng 2 năm nhuận) | Tháng = 2, Năm = 2024 | Tháng 2 năm 2024 có 29 ngày | 2024 chia hết cho 4, là năm nhuận |
| **TC07_04** | Boundary (Tháng 2 năm thường) | Tháng = 2, Năm = 2023 | Tháng 2 năm 2023 có 28 ngày | 2023 không nhuận |
| **TC07_05** | Boundary (Năm tròn thế kỷ không nhuận) | Tháng = 2, Năm = 1900 | Tháng 2 năm 1900 có 28 ngày | 1900 chia hết cho 100 nhưng không chia hết 400 |
| **TC07_06** | Invalid (Tháng không hợp lệ) | Tháng = 13, Năm = 2024 | Tháng không hợp lệ! | Kiểm tra giá trị tháng > 12 |

### Bài 8.1: Giải phương trình bậc nhất ax + b = 0.
- **Tệp mã nguồn:** `Bài 8_1.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC08_1_01** | Normal (Có nghiệm duy nhất) | a = 2, b = -6 | Phương trình có nghiệm duy nhất x = 3.0 | Trường hợp a != 0 |
| **TC08_1_02** | Special (Vô số nghiệm) | a = 0, b = 0 | Phương trình có vô số nghiệm | Trường hợp a = 0 và b = 0 |
| **TC08_1_03** | Special (Vô nghiệm) | a = 0, b = 5 | Phương trình vô nghiệm | Trường hợp a = 0 và b != 0 |

### Bài 8.2: Giải phương trình bậc hai ax^2 + bx + c = 0.
- **Tệp mã nguồn:** `Bài 8_2.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC08_2_01** | Normal (Delta > 0, 2 nghiệm) | a = 1, b = -5, c = 6 | Phương trình có 2 nghiệm phân biệt: x1 = 3.0, x2 = 2.0 | Kiểm tra delta dương |
| **TC08_2_02** | Boundary (Delta = 0, nghiệm kép) | a = 1, b = -4, c = 4 | Phương trình có nghiệm kép x = 2.0 | Kiểm tra delta bằng 0 |
| **TC08_2_03** | Normal (Delta < 0, vô nghiệm thực) | a = 1, b = 1, c = 2 | Phương trình vô nghiệm thực | Kiểm tra delta âm |
| **TC08_2_04** | Boundary (a = 0, quy về bậc nhất) | a = 0, b = 2, c = -4 | Phương trình có 1 nghiệm x = 2.0 | Xử lý khi hệ số a = 0 |

### Bài 8.3: Giải phương trình trùng phương ax^4 + bx^2 + c = 0 bằng cách đặt t = x^2 (t >= 0).
- **Tệp mã nguồn:** `Bài 8_3.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC08_3_01** | Normal (4 nghiệm) | a = 1, b = -5, c = 4 | Nghiệm: x = 2.0, -2.0, 1.0, -1.0 | Có 2 nghiệm t dương (t=4, t=1) |
| **TC08_3_02** | Normal (2 nghiệm) | a = 1, b = 3, c = -4 | Nghiệm: x = 1.0, -1.0 | t1 = 1 (nhận), t2 = -4 (loại) |
| **TC08_3_03** | Normal (Vô nghiệm) | a = 1, b = 2, c = 5 | Phương trình vô nghiệm | Delta âm hoặc cả hai t đều âm |

### Bài 8.4: Giải hệ phương trình bậc nhất 2 ẩn {a1*x + b1*y = c1; a2*x + b2*y = c2} bằng phương pháp định thức Cramer.
- **Tệp mã nguồn:** `Bài 8_4.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC08_4_01** | Normal (Nghiệm duy nhất) | a1=2, b1=1, c1=5<br>a2=1, b2=3, c2=10 | Hệ có nghiệm duy nhất: x = 1.0, y = 3.0 | D = 5 != 0 |
| **TC08_4_02** | Special (Vô số nghiệm) | a1=1, b1=2, c1=3<br>a2=2, b2=4, c2=6 | Hệ có vô số nghiệm | D = 0, Dx = 0, Dy = 0 |
| **TC08_4_03** | Special (Vô nghiệm) | a1=1, b1=2, c1=3<br>a2=1, b2=2, c2=5 | Hệ vô nghiệm | D = 0 nhưng Dx != 0 hoặc Dy != 0 |

### Bài 9: Kiểm tra 3 số a, b, c có tạo thành tam giác không. Nếu có, xác định loại tam giác (đều, vuông, cân, vuông cân, thường).
- **Tệp mã nguồn:** `Bài 9.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC09_01** | Normal (Tam giác đều) | a = 5, b = 5, c = 5 | Đây là tam giác đều | a == b == c |
| **TC09_02** | Normal (Tam giác vuông) | a = 3, b = 4, c = 5 | Đây là tam giác vuông | 3^2 + 4^2 = 5^2 |
| **TC09_03** | Normal (Tam giác cân) | a = 5, b = 5, c = 6 | Đây là tam giác cân | Hai cạnh bằng nhau |
| **TC09_04** | Normal (Tam giác thường) | a = 4, b = 5, c = 6 | Đây là tam giác thường | Thỏa bất đẳng thức tam giác |
| **TC09_05** | Invalid (Không phải tam giác) | a = 1, b = 2, c = 10 | Ba cạnh không tạo thành tam giác! | 1 + 2 < 10 |
| **TC09_06** | Boundary (Tổng hai cạnh bằng cạnh thứ 3) | a = 3, b = 4, c = 7 | Ba cạnh không tạo thành tam giác! | 3 + 4 = 7 không thỏa bất đẳng thức nghiêm ngặt |

### Bài 10: Xét học bổng đối với điểm trung bình (DTB): DTB >= 9.0: Xuất sắc; 8.0 <= DTB < 9.0: Giỏi; 7.0 <= DTB < 8.0: Khá; < 7.0: Không được học bổng.
- **Tệp mã nguồn:** `Bài 10.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC10_01** | Normal (Xuất sắc) | DTB = 9.5 | Học bổng Xuất sắc | Điểm trong khoảng [9.0, 10.0] |
| **TC10_02** | Boundary (= 9.0) | DTB = 9.0 | Học bổng Xuất sắc | Kiểm tra biên 9.0 |
| **TC10_03** | Normal (Giỏi) | DTB = 8.5 | Học bổng Giỏi | Điểm trong khoảng [8.0, 9.0) |
| **TC10_04** | Normal (Khá) | DTB = 7.5 | Học bổng Khá | Điểm trong khoảng [7.0, 8.0) |
| **TC10_05** | Normal (Không đạt) | DTB = 6.5 | Không được xét học bổng | Điểm dưới 7.0 |
| **TC10_06** | Invalid (Ngoài thang điểm 10) | DTB = 11.0 | Điểm trung bình không hợp lệ! | Điểm ngoài khoảng [0, 10] |

### Bài 11: Nhập năm sản xuất máy tính, tính tuổi thọ và đưa ra đề xuất (>= 6 năm: Thay thế; 4-5 năm: Nâng cấp linh kiện; < 4 năm: Sử dụng bình thường).
- **Tệp mã nguồn:** `Bài 11.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC11_01** | Normal (Máy cũ) | Năm = 2017 (tuổi = 9) | Đề xuất: Nên thay thế máy tính mới | Thời gian sử dụng dài |
| **TC11_02** | Normal (Máy trung bình) | Năm = 2021 (tuổi = 5) | Đề xuất: Cần nâng cấp RAM/SSD | Thời gian sử dụng 4-5 năm |
| **TC11_03** | Normal (Máy mới) | Năm = 2024 (tuổi = 2) | Đề xuất: Sử dụng bình thường, bảo dưỡng định kỳ | Thời gian sử dụng dưới 4 năm |
| **TC11_04** | Invalid (Năm tương lai) | Năm = 2030 | Năm sản xuất không hợp lệ! | Năm sản xuất lớn hơn năm hiện tại |

### Bài 12: Nhập tuổi và đưa ra phân loại lứa tuổi (Tuổi < 12: Trẻ em; 12-17: Vị thành niên; 18-59: Trưởng thành; >= 60: Người cao tuổi).
- **Tệp mã nguồn:** `Bài 12.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC12_01** | Normal (Trẻ em) | Tuổi = 8 | Lứa tuổi: Trẻ em | Tuổi dưới 12 |
| **TC12_02** | Normal (Vị thành niên) | Tuổi = 15 | Lứa tuổi: Vị thành niên | Khoảng 12-17 tuổi |
| **TC12_03** | Normal (Trưởng thành) | Tuổi = 25 | Lứa tuổi: Trưởng thành | Khoảng 18-59 tuổi |
| **TC12_04** | Normal (Cao tuổi) | Tuổi = 65 | Lứa tuổi: Người cao tuổi | Tuổi từ 60 trở lên |
| **TC12_05** | Invalid (Tuổi âm) | Tuổi = -5 | Tuổi không hợp lệ! | Tuổi phải là số nguyên dương |

### Bài 13: Nhập số N từ bàn phím, sử dụng vòng lặp while yêu cầu nhập lại cho đến khi thỏa mãn 0 < N < 100.
- **Tệp mã nguồn:** `Bài 13.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC13_01** | Normal (Hợp lệ ngay lần đầu) | N = 45 | Nhập thành công N = 45 | Giá trị nằm trọn trong khoảng (0, 100) |
| **TC13_02** | Boundary (Nhập lại số <= 0 rồi hợp lệ) | Lần 1: -5<br>Lần 2: 50 | Yêu cầu nhập lại -> Nhập thành công N = 50 | Xử lý kiểm tra điều kiện biên dưới |
| **TC13_03** | Boundary (Nhập lại số >= 100 rồi hợp lệ) | Lần 1: 100<br>Lần 2: 99 | Yêu cầu nhập lại -> Nhập thành công N = 99 | Kiểm tra điều kiện biên trên |

### Bài 14: Bài 14_1: In các số từ 1 đến 100. Bài 14_2: In các số từ 100 về 1.
- **Tệp mã nguồn:** `Bài 14_1.py, Bài 14_2.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC14_01** | Normal (Bài 14_1) | Không yêu cầu nhập | In dãy: 1 2 3 ... 100 | Kiểm tra vòng lặp range(1, 101) |
| **TC14_02** | Normal (Bài 14_2) | Không yêu cầu nhập | In dãy: 100 99 98 ... 1 | Kiểm tra vòng lặp lùi range(100, 0, -1) |

### Bài 15: Bài 15_1: In các số từ 1 đến 100 chia hết cho 3. Bài 15_2: In các số từ 99 về 1 chia hết cho 7.
- **Tệp mã nguồn:** `Bài 15_1.py, Bài 15_2.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC15_01** | Normal (Bài 15_1) | Không yêu cầu nhập | In dãy: 3 6 9 ... 99 | Kiểm tra bước nhảy hoặc điều kiện chia hết cho 3 |
| **TC15_02** | Normal (Bài 15_2) | Không yêu cầu nhập | In dãy: 98 91 84 ... 7 | Kiểm tra các bội số của 7 từ 99 về 1 (số đầu 98, số cuối 7) |

---

## PHẦN 2: VÒNG LẶP, TÍNH TOÁN DÃY SỐ VÀ XỬ LÝ CHỮ SỐ (BÀI 16 – BÀI 25)

### Bài 16: Tính tổng của 50 số nguyên liên tiếp từ 1 đến 50: S = 1 + 2 + ... + 50.
- **Tệp mã nguồn:** `Bài 16.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC16_01** | Normal | Không yêu cầu nhập | Tổng S = 1275 | Công thức: 50 * 51 / 2 = 1275 |

### Bài 17: Tính tổng của 50 số nguyên từ 100 giảm dần về 51: S = 100 + 99 + ... + 51.
- **Tệp mã nguồn:** `Bài 17.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC17_01** | Normal | Không yêu cầu nhập | Tổng S = 3775 | Công thức: 50 * (100 + 51) / 2 = 3775 |

### Bài 18: Tính tổng của 50 số chẵn đầu tiên bắt đầu từ 2 (2 + 4 + ... + 100).
- **Tệp mã nguồn:** `Bài 18.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC18_01** | Normal | Không yêu cầu nhập | Tổng S = 2550 | Công thức: 50 * 51 = 2550 |

### Bài 19: Tính tổng của 50 số lẻ đầu tiên bắt đầu từ 1 (1 + 3 + ... + 99).
- **Tệp mã nguồn:** `Bài 19.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC19_01** | Normal | Không yêu cầu nhập | Tổng S = 2500 | Công thức: 50^2 = 2500 |

### Bài 20: Tính tổng của 20 số bội của 5 từ 5 đến 100: S = 5 + 10 + ... + 100.
- **Tệp mã nguồn:** `Bài 20.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC20_01** | Normal | Không yêu cầu nhập | Tổng S = 1050 | Công thức: 5 * (1 + 2 + ... + 20) = 5 * 210 = 1050 |

### Bài 21: Nhập số nguyên n từ bàn phím và tính giai thừa n! (n >= 0).
- **Tệp mã nguồn:** `Bài 21.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC21_01** | Normal | n = 5 | 5! = 120 | Kiểm tra tính giai thừa thông thường |
| **TC21_02** | Boundary (n = 0) | n = 0 | 0! = 1 | Kiểm tra quy ước 0! = 1 |
| **TC21_03** | Boundary (n = 1) | n = 1 | 1! = 1 | Kiểm tra 1! = 1 |
| **TC21_04** | Invalid (n âm) | n = -3 | Không thể tính giai thừa cho số âm! | Kiểm tra điều kiện đầu vào hợp lệ |

### Bài 22: Nhập số nguyên N bất kỳ và kiểm tra N có phải là số nguyên tố không.
- **Tệp mã nguồn:** `Bài 22.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC22_01** | Normal (Số nguyên tố) | N = 29 | 29 là số nguyên tố | Số chỉ chia hết cho 1 và chính nó |
| **TC22_02** | Boundary (Số 2) | N = 2 | 2 là số nguyên tố | Số nguyên tố nhỏ nhất và chẵn duy nhất |
| **TC22_03** | Boundary (Số 0, 1) | N = 1 | 1 không phải là số nguyên tố | Số < 2 không phải nguyên tố |
| **TC22_04** | Normal (Hợp số) | N = 35 | 35 không phải là số nguyên tố | Chia hết cho 5 và 7 |
| **TC22_05** | Invalid (Số âm) | N = -7 | -7 không phải là số nguyên tố | Số âm không phải số nguyên tố |

### Bài 23: In ra 10 số đầu tiên của dãy Fibonacci (0, 1, 1, 2, 3, 5, 8, 13, 21, 34).
- **Tệp mã nguồn:** `Bài 23.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC23_01** | Normal | Không yêu cầu nhập | Dãy Fibonacci: 0 1 1 2 3 5 8 13 21 34 | Kiểm tra chính xác 10 phần tử đầu tiên |

### Bài 24.1: Nhập số nguyên dương N và đếm số lượng chữ số của N.
- **Tệp mã nguồn:** `Bài 24_1.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC24_1_01** | Normal (Nhiều chữ số) | N = 123456 | Số 123456 có 6 chữ số | Kiểm tra đếm đúng 6 chữ số |
| **TC24_1_02** | Boundary (1 chữ số) | N = 7 | Số 7 có 1 chữ số | Kiểm tra số có 1 chữ số |
| **TC24_1_03** | Invalid (N <= 0) | N = -123 | N phải là số nguyên dương. | Kiểm tra thông báo khi nhập sai điều kiện |

### Bài 24.2: Nhập số nguyên dương N và tính tổng các chữ số của N.
- **Tệp mã nguồn:** `Bài 24_2.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC24_2_01** | Normal | N = 3456 | Tổng các chữ số của 3456 là: 18 | 3 + 4 + 5 + 6 = 18 |
| **TC24_2_02** | Boundary | N = 9 | Tổng các chữ số của 9 là: 9 | Kiểm tra số có 1 chữ số |
| **TC24_2_03** | Invalid | N = 0 | N phải là số nguyên dương. | Xử lý khi nhập N = 0 |

### Bài 24.3 (Bài 25): Nhập số nguyên dương N và tìm chữ số lớn nhất của N (đại diện cho bài tập 24-25 xử lý chữ số nâng cao).
- **Tệp mã nguồn:** `Bài 24_3.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC24_3_01** | Normal | N = 28531 | Chữ số lớn nhất của 28531 là: 8 | Tìm Max giữa các chữ số |
| **TC24_3_02** | Special (Toàn số giống nhau) | N = 777 | Chữ số lớn nhất của 777 là: 7 | Các chữ số đồng nhất |
| **TC24_3_03** | Invalid | N = -45 | N phải là số nguyên dương. | Bắt lỗi số âm |

---

## PHẦN 3: THUẬT TOÁN HÌNH HỌC, SỐ HỌC VÀ CHUYÊN ĐỀ LIST/TUPLE (BÀI 26 – BÀI 33)

### Bài 26: Tính tổng nghịch đảo S = 1 + 1/2 + 1/3 + ... + 1/N với N > 0.
- **Tệp mã nguồn:** `Bài 26.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC26_01** | Normal | N = 4 | Tổng S = 2.0833 | 1 + 1/2 + 1/3 + 1/4 = 2.0833 |
| **TC26_02** | Boundary (N = 1) | N = 1 | Tổng S = 1.0000 | Kiểm tra cận dưới |
| **TC26_03** | Invalid (N <= 0) | N = -5 | Vui lòng nhập số nguyên dương N > 0! | Bắt lỗi N không hợp lệ |

### Bài 27: Tính tổng bình phương các số lẻ từ 1 đến N: S = 1^2 + 3^2 + 5^2 + ...
- **Tệp mã nguồn:** `Bài 27.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC27_01** | Normal | N = 5 | Tổng bình phương lẻ S = 35 | 1^2 + 3^2 + 5^2 = 1 + 9 + 25 = 35 |
| **TC27_02** | Boundary (N chẵn) | N = 6 | Tổng bình phương lẻ S = 35 | Chỉ lấy các số lẻ 1, 3, 5 <= 6 |
| **TC27_03** | Boundary (N = 1) | N = 1 | Tổng bình phương lẻ S = 1 | 1^2 = 1 |

### Bài 28: Tìm ước số chung lớn nhất (USCLN) và bội số chung nhỏ nhất (BSCNN) của 2 số a, b nguyên dương.
- **Tệp mã nguồn:** `Bài 28.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC28_01** | Normal | a = 12, b = 18 | USCLN(12, 18) = 6<br>BSCNN(12, 18) = 36 | Kiểm tra thuật toán Euclid |
| **TC28_02** | Normal (Nguyên tố cùng nhau) | a = 7, b = 11 | USCLN(7, 11) = 1<br>BSCNN(7, 11) = 77 | Hai số nguyên tố |
| **TC28_03** | Boundary (Bội của nhau) | a = 8, b = 24 | USCLN(8, 24) = 8<br>BSCNN(8, 24) = 24 | a là ước của b |

### Bài 29: Vẽ tam giác cân rỗng bằng các dấu sao '*' với chiều cao h nhập từ bàn phím.
- **Tệp mã nguồn:** `Bài 29.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC29_01** | Normal (h = 4) | h = 4 |    *<br>  * *<br> *   *<br>******* | Vẽ đúng tam giác cân rỗng 4 dòng |
| **TC29_02** | Boundary (h = 1) | h = 1 | * | Tam giác 1 điểm |
| **TC29_03** | Invalid (h <= 0) | h = -2 | Chiều cao h phải lớn hơn 0! | Kiểm tra giá trị âm |

### Bài 30: Vẽ hình chữ nhật rỗng bằng các dấu sao '*' với chiều dài và chiều rộng nhập từ bàn phím.
- **Tệp mã nguồn:** `Bài 30.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC30_01** | Normal | Dài = 6, Rộng = 4 | ******<br>*    *<br>*    *<br>****** | Vẽ viền hình chữ nhật kích thước 4x6 |
| **TC30_02** | Special (Hình vuông) | Dài = 3, Rộng = 3 | ***<br>* *<br>*** | Vẽ viền kích thước 3x3 |
| **TC30_03** | Invalid | Dài = 0, Rộng = 5 | Kích thước phải lớn hơn 0! | Bắt lỗi kích thước không hợp lệ |

### Bài 31: Nhập vào 1 số từ 0 đến 9 và in ra chữ số tương ứng bằng chữ (Không, Một, ..., Chín).
- **Tệp mã nguồn:** `Bài 31.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC31_01** | Normal | Số = 5 | Năm | Đọc số 5 |
| **TC31_02** | Boundary (Số 0) | Số = 0 | Không | Đọc số biên 0 |
| **TC31_03** | Boundary (Số 9) | Số = 9 | Chín | Đọc số biên 9 |
| **TC31_04** | Invalid | Số = 12 | Số nhập vào phải từ 0 đến 9! | Kiểm tra số ngoài phạm vi |

### Bài 32: Tính dân số thành phố sau 10 năm nữa (dân số ban đầu: 6.000.000, tốc độ tăng: 1.8%/năm).
- **Tệp mã nguồn:** `Bài 32.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC32_01** | Normal | Không yêu cầu nhập | Dân số sau 10 năm: ~7,171,787 người | Công thức lãi kép: P * (1 + r)^10 |

### Bài 33: Giải bài toán dân gian 'Trăm trâu, trăm cỏ' với các phương pháp tối ưu (3 vòng lặp, 2 vòng lặp, 1 vòng lặp, bài toán tổng quát N trâu M cỏ).
- **Tệp mã nguồn:** `Bài 33_1.py đến Bài 33_5.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC33_01** | Normal (Bài 33_1-3) | Không yêu cầu nhập | Phương án 1: Trâu đứng = 4, nằm = 18, già = 78<br>Phương án 2: Trâu đứng = 8, nằm = 11, già = 81<br>Phương án 3: Trâu đứng = 12, nằm = 4, già = 84 | Kiểm tra đủ 3 nghiệm nguyên dương |
| **TC33_02** | Normal (Bài 33_4: Tổng quát) | N = 100, M = 100 | Tìm ra đúng 3 phương án chuẩn | Kiểm tra với đầu vào N=100, M=100 |
| **TC33_03** | Special (Bài 33_4: Vô nghiệm) | N = 10, M = 10 | Không có phương án nào thỏa mãn đề bài! | Kiểm tra khi không có nghiệm thỏa mãn |

### Bổ trợ List & Tuple: Chuyên đề thực hành thao tác trên List (thêm, sửa, xóa, hoán đổi, lọc chẵn lẻ, tính tổng, bình phương) và Tuple (đếm tần suất, lọc chuỗi 'p', đếm số nguyên tố, tổng tích lũy).
- **Tệp mã nguồn:** `List_L (L1-L6), Tuple_T (T1-T4)`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC_LT_01** | Normal (L1: CRUD List) | DS: ['C', 'C++', 'Java','JavaScript','PHP'] | DS sau xử lý: ['Python', 'C++', 'Java', 'JavaScript', 'Hello'] | Kiểm tra pop, insert, gán giá trị |
| **TC_LT_02** | Normal (L3: Lọc phần tử lẻ) | DS: [1, 5, 7, 8, 4, 6, 9, 0] | Kết quả: [1, 5, 7, 9] | Xóa các phần tử chia hết cho 2 |
| **TC_LT_03** | Normal (T3: Đếm SNT Tuple) | DS: [2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | Số lượng số nguyên tố: 5 (2, 3, 5, 7, 11) | Đếm chính xác số nguyên tố |
| **TC_LT_04** | Normal (T4: Tổng tích lũy) | DS: [1, 3, 5, 7] | Tổng tích lũy: [1, 4, 9, 16] | Tính prefix sum của danh sách |

---

## PHẦN 4: BÀI TOÁN CỔ ĐIỂN, NGOẠI LỆ, MẢNG VÀ DICTIONARY (BÀI 34 – BÀI 39)

### Bài 34: Giải bài toán dân gian: 'Vừa gà vừa chó / Bó lại cho tròn / Ba mươi sáu con / Một trăm chân chẵn'.
- **Tệp mã nguồn:** `Bài 34.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC34_01** | Normal | Không yêu cầu nhập | Số gà: 22 con, Số chó: 14 con | Kiểm tra: 22 + 14 = 36 con; 22*2 + 14*4 = 100 chân |

### Bài 35: Nhập số nguyên dương n (n <= 100). In ma trận kích thước n x n với n số nguyên liên tiếp, dòng i bắt đầu từ i.
- **Tệp mã nguồn:** `Bài 35.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC35_01** | Normal (n = 3) | n = 3 | 1 2 3<br>2 3 4<br>3 4 5 | Ma trận vuông 3x3 tăng dần theo dòng |
| **TC35_02** | Boundary (n = 1) | n = 1 | 1 | Ma trận 1x1 |
| **TC35_03** | Invalid (n > 100) | n = 105 | Vui lòng nhập n trong khoảng (0, 100]! | Kiểm tra ràng buộc n <= 100 |

### Bài 36: Cho phép nhập các số nguyên cho đến khi nhập 'done'. In ra Max và Min. Dùng try/except xử lý ngoại lệ.
- **Tệp mã nguồn:** `Bài 36.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC36_01** | Normal | Nhập: 10, 25, -3, 8, done | Số lớn nhất: 25<br>Số nhỏ nhất: -3 | Kiểm tra tính Max/Min với tập số hợp lệ |
| **TC36_02** | Invalid / Exception | Nhập: 15, abc, 20, done | Lỗi: 'abc' không phải là số nguyên! Vui lòng nhập lại.<br>Max = 20, Min = 15 | Kiểm tra khối try/except bắt lỗi ValueError |
| **TC36_03** | Boundary (Không có số nào) | Nhập: done ngay | Chưa có số nào được nhập! | Kiểm tra khi danh sách rỗng |

### Bài 37: Nhập tuổi cha và con (cha hơn con >= 25). Tính sau bao nhiêu năm nữa tuổi cha gấp đôi tuổi con.
- **Tệp mã nguồn:** `Bài 37.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC37_01** | Normal | Tuổi cha = 35, Tuổi con = 5 | Sau 25 năm nữa thì tuổi cha gấp đôi tuổi con (Cha 60, Con 30) | Hiệu số tuổi: 30; tuổi con khi gấp đôi: 30 => cần 25 năm |
| **TC37_02** | Boundary (Tuổi cha gấp đôi ngay hiện tại) | Tuổi cha = 50, Tuổi con = 25 | Hiện tại tuổi cha đã gấp đôi tuổi con (0 năm nữa) | Kiểm tra khi đã thỏa mãn |
| **TC37_03** | Invalid (Cha không hơn con 25 tuổi) | Tuổi cha = 30, Tuổi con = 15 | Tuổi con phải lớn hơn 0 và tuổi cha phải hơn con ít nhất 25 tuổi! Nhập lại. | Kiểm tra ràng buộc hiệu tuổi |

### Bài 38: Tạo ngẫu nhiên mảng a gồm N phần tử nguyên: 38_1: Sắp xếp tăng dần; 38_2: Loại bỏ phần tử trùng lặp (duy nhất).
- **Tệp mã nguồn:** `Bài 38_1.py, Bài 38_2.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC38_01** | Normal (Bài 38_1) | N = 6 (VD mảng: [15, 3, 9, 3, 21, 8]) | Mảng sau khi sắp xếp tăng dần: [3, 3, 8, 9, 15, 21] | Kiểm tra thứ tự tăng dần |
| **TC38_02** | Normal (Bài 38_2) | N = 6 (VD mảng: [15, 3, 9, 3, 21, 8]) | Mảng sau khi loại bỏ trùng lặp: [15, 3, 9, 21, 8] | Mỗi phần tử chỉ xuất hiện duy nhất 1 lần |

### Bài 39: Chương trình Menu chọn thực hiện các công việc xử lý mảng (0 < N < 50), mỗi công việc được thực hiện trên một hàm riêng biệt: Nhập mảng, Tìm Max, Tìm Min, Dương chẵn Max, Âm lẻ Min, Tính tổng, Tính trung bình cộng, Sắp xếp tăng dần, Sắp xếp giảm dần.
- **Tệp mã nguồn:** `Bài 39.py (Gộp Menu từ Bài 39_1 đến Bài 39_9)`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC39_01** | Normal (CN 1: Nhập mảng) | N = 5<br>a = [10, -3, 8, -7, 6] | Nhập thành công mảng 5 phần tử | Kiểm tra nhập mảng đúng chuẩn điều kiện 0 < N < 50 |
| **TC39_02** | Normal (CN 2 & 3: Max/Min) | Mảng = [-7, 12, -3, 8, -9, 4] | Max = 12<br>Min = -9 | Tìm giá trị lớn nhất và nhỏ nhất trong mảng hỗn hợp |
| **TC39_03** | Normal (CN 4: Dương chẵn Max) | Mảng = [-7, 12, -3, 8, -9, 4] | Dương chẵn Max: 12 | Lọc các số > 0 và chẵn, tìm Max |
| **TC39_04** | Exception (CN 4: Không có dương chẵn) | Mảng = [-2, -8, 1, 3, 5] | Thông báo: Mảng không có phần tử dương chẵn nào | Xử lý khi mảng không chứa số dương chẵn |
| **TC39_05** | Normal (CN 5: Âm lẻ Min) | Mảng = [-7, 12, -3, 8, -9, 4] | Âm lẻ Min: -9 | Lọc các số < 0 và lẻ, tìm Min |
| **TC39_06** | Exception (CN 5: Không có âm lẻ) | Mảng = [2, 4, -2, -6, 8] | Thông báo: Mảng không có phần tử âm lẻ nào | Xử lý khi mảng không chứa số âm lẻ |
| **TC39_07** | Normal (CN 6 & 7: Tổng & TBC) | Mảng = [10, 20, 30, 40] | Tổng = 100<br>Trung bình cộng = 25.00 | Tính tổng sum() và TBC sum()/len() |
| **TC39_08** | Normal (CN 8 & 9: Sắp xếp) | Mảng = [9, -2, 5, 0] | Tăng dần: [-2, 0, 5, 9]<br>Giảm dần: [9, 5, 0, -2] | Kiểm tra sắp xếp tăng và giảm mà không làm hỏng mảng gốc |
| **TC39_09** | Boundary / Invalid (Nhập N sai) | Lần 1: N = -5<br>Lần 2: N = 55<br>Lần 3: N = 4 | Báo lỗi yêu cầu 0 < N < 50 cho đến khi nhập N = 4 | Kiểm tra vòng lặp try/except kiểm soát miền giá trị của N |
| **TC39_10** | Special (Chưa nhập mảng chọn CN 2-10) | Mảng = [] (Chưa nhập)<br>Chọn chức năng: 2 | >> CẢNH BÁO: Bạn chưa nhập mảng! Vui lòng chọn chức năng 1 trước. | Kiểm soát thứ tự thao tác của người dùng trên Menu |

### Bổ trợ Dictionary: Chuyên đề thực hành thao tác nâng cao trên Dictionary: Tạo từ điển, đếm tần suất danh sách, sinh dict bình phương 1-15, tính tổng value số, gộp 2 dict cộng dồn value, đếm số value dạng danh sách.
- **Tệp mã nguồn:** `Dict1.py đến Dict6.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC_D_01** | Normal (Dict2: Đếm tần suất) | List = ['a', 1, 1, 'b', 4, 4, 'a', 2] | Dict: {'a': 2, 1: 2, 'b': 1, 4: 2, 2: 1} | Đếm chính xác số lần xuất hiện |
| **TC_D_02** | Normal (Dict3: Bình phương 1-15) | Không yêu cầu nhập | Dict: {1: 1, 2: 4, 3: 9, ..., 15: 225} | Tạo dict với key từ 1 đến 15 |
| **TC_D_03** | Normal (Dict5: Gộp cộng dồn) | d1 = {'a': 100, 'b': 200, 'c': 300}<br>d2 = {'a': 300, 'b': 200, 'd': 400} | d3 = {'a': 400, 'b': 400, 'c': 300, 'd': 400} | Cộng dồn giá trị với các key trùng nhau |
| **TC_D_04** | Normal (Dict6: Đếm value là list) | dict = {'A': [1,2,3], 'B': 'Python', 'C': [4,5]} | Số lượng phần tử có value là List: 2 | Kiểm tra type(val) == list |

---

## PHẦN 5: HÀM, ĐỆ QUY, XỬ LÝ CHUỖI VÀ TỆP TIN FILE I/O (BÀI 40 – BÀI 60)

### Bài 40: Nhập số nguyên n >= 1, sử dụng vòng lặp để in ra dãy số theo quy luật và đúng định dạng yêu cầu.
- **Tệp mã nguồn:** `Bài 40_1.py, Bài 40_2.py, Bài 40_3.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC40_01** | Normal (n = 5) | n = 5 | Dãy số in theo quy luật: 1, 2, 3, 4, 5 (hoặc dạng kim tự tháp) | In đúng định dạng n dòng |
| **TC40_02** | Boundary (n = 1) | n = 1 | 1 | Kiểm tra giá trị biên dưới hợp lệ |
| **TC40_03** | Invalid (n < 1) | n = -2 | Vui lòng nhập số nguyên n >= 1! | Kiểm tra thông báo lỗi khi n < 1 |

### Bài 41: Nhập 3 số thực num1, num2, num3. Xây dựng hàm total() tính tổng và hiển thị kết quả.
- **Tệp mã nguồn:** `Bài 41_1.py, Bài 41_2.py, Bài 41_3.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC41_01** | Normal | num1 = 2.5, num2 = 3.5, num3 = 4.0 | Tổng 3 số thực là: 10.0 | total(2.5, 3.5, 4.0) = 10.0 |
| **TC41_02** | Normal (Có số âm) | num1 = -5.0, num2 = 10.5, num3 = -2.5 | Tổng 3 số thực là: 3.0 | Tính đúng tổng các số âm dương |

### Bài 42: Xây dựng hàm factorial(n) tính giai thừa bằng phương pháp đệ quy với n >= 0.
- **Tệp mã nguồn:** `Bài 42_1.py đến Bài 42_4.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC42_01** | Normal | n = 6 | factorial(6) = 720 | Gọi đệ quy 6 * 5! = 720 |
| **TC42_02** | Boundary (n = 0) | n = 0 | factorial(0) = 1 | Điều kiện dừng cơ sở của đệ quy |
| **TC42_03** | Invalid (n < 0) | n = -4 | Lỗi: n phải là số nguyên không âm (n >= 0)! | Bắt lỗi tham số âm trong đệ quy |

### Bài 43: Xây dựng hàm is_even_odd(n) để kiểm tra số chẵn hay số lẻ và hiển thị kết quả.
- **Tệp mã nguồn:** `Bài 43.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC43_01** | Normal (Số chẵn) | n = 14 | 14 là số chẵn | Hàm trả về kết luận chẵn |
| **TC43_02** | Normal (Số lẻ) | n = 21 | 21 là số lẻ | Hàm trả về kết luận lẻ |
| **TC43_03** | Boundary (n = 0) | n = 0 | 0 là số chẵn | Kiểm tra số 0 |

### Bài 44: Nhập chuỗi text. Xây dựng hàm count_words(text) tách từ dựa trên khoảng trắng, in mỗi từ trên một dòng và trả về tổng số từ.
- **Tệp mã nguồn:** `Bài 44.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC44_01** | Normal | text = 'Hoc vien Cong nghe Buu chinh' | Hoc<br>vien<br>Cong<br>nghe<br>Buu<br>chinh<br>Tổng số từ: 6 | Tách đúng từng từ và đếm tổng |
| **TC44_02** | Special (Nhiều khoảng trắng liên tiếp) | text = '  Python   rat    hay  ' | Python<br>rat<br>hay<br>Tổng số từ: 3 | Xử lý tách từ chuẩn xác khi có khoảng trắng thừa |
| **TC44_03** | Boundary (Chuỗi rỗng) | text = '' | Tổng số từ: 0 | Xử lý chuỗi không có từ nào |

### Bài 45: Nhập chuỗi text, duyệt từng ký tự đếm số lượng chữ hoa (A-Z) và chữ thường (a-z), bỏ qua các ký tự khác.
- **Tệp mã nguồn:** `Bài 45_1.py, Bài 45_2.py, Bài 45_3.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC45_01** | Normal | text = 'Hello World 2026!' | Số chữ hoa: 2 (H, W)<br>Số chữ thường: 8 (e,l,l,o,o,r,l,d) | Bỏ qua số và ký tự đặc biệt |
| **TC45_02** | Special (Toàn chữ hoa) | text = 'PYTHON' | Số chữ hoa: 6<br>Số chữ thường: 0 | Kiểm tra chuỗi thuần chữ hoa |
| **TC45_03** | Special (Không có chữ cái) | text = '123456 @#$' | Số chữ hoa: 0<br>Số chữ thường: 0 | Kiểm tra khi chỉ gồm số và ký hiệu |

### Bài 46: Nhập chuỗi text, phân tích chuỗi: tách thành các từ, xác định độ dài từng từ và tìm từ có độ dài lớn nhất.
- **Tệp mã nguồn:** `Bài 46_1.py, Bài 46_2.py, Bài 46_3.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC46_01** | Normal | text = 'Lap trinh Python that tuyet voi' | Từ dài nhất: 'trinh' (hoặc 'tuyet') - Độ dài: 5 | Tìm từ có length lớn nhất |
| **TC46_02** | Special (Các từ bằng nhau) | text = 'Ba con meo' | Từ dài nhất: 'con' (Độ dài: 3) | Xử lý khi có nhiều từ cùng độ dài |
| **TC46_03** | Normal (Một từ rất dài) | text = 'Chuc mung sinh nhat Internationalization' | Từ dài nhất: 'Internationalization' - Độ dài: 20 | Tìm từ dài vượt trội |

### Bài 47: Làm việc với tệp store.txt lưu điểm thi: Tạo tệp, đọc vào List, hiển thị, phân loại điểm: Excellent (>=8), Pass (5<=điểm<8), Fail (<5), đếm tổng số theo nhóm.
- **Tệp mã nguồn:** `Bài 47_1.py đến Bài 47_5.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC47_01** | Normal (Bài 47_1: Ghi file) | Điểm: [8.5, 7.0, 4.5, 9.0, 6.5] | Tạo và ghi thành công file store.txt | Tạo file và ghi từng dòng |
| **TC47_02** | Normal (Bài 47_2,3: Đọc file) | File store.txt có sẵn điểm | Đọc ra List: [8.5, 7.0, 4.5, 9.0, 6.5] và in ra màn hình | Mở file chế độ 'r' và parse float |
| **TC47_03** | Normal (Bài 47_4,5: Phân loại) | Điểm: [8.5, 7.0, 4.5, 9.0, 6.5] | Excellent: 2 (8.5, 9.0)<br>Pass: 2 (7.0, 6.5)<br>Fail: 1 (4.5) | Phân loại chuẩn xác 3 mức và thống kê số lượng |

### Bài 48: Tách chuỗi thành các từ, lưu mỗi từ và độ dài vào một Tuple (word, length) trong List, hiển thị danh sách các Tuple.
- **Tệp mã nguồn:** `Bài 48_1.py, Bài 48_2.py, Bài 48_3.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC48_01** | Normal | text = 'Toi yeu Python' | Kết quả: [('Toi', 3), ('yeu', 3), ('Python', 6)] | Đúng cấu trúc List chứa các Tuple |
| **TC48_02** | Special (Từ đơn ký tự) | text = 'A B C' | Kết quả: [('A', 1), ('B', 1), ('C', 1)] | Xử lý các từ 1 ký tự |

### Bài 49: Nhập số lượng khách hàng n, nhập tên và tuổi cho từng khách hàng, lưu vào Dictionary {Tên: Tuổi} và hiển thị theo đúng thứ tự.
- **Tệp mã nguồn:** `Bài 49_1.py đến Bài 49_4.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC49_01** | Normal | n = 2<br>KH1: 'An', 20<br>KH2: 'Binh', 25 | Dictionary: {'An': 20, 'Binh': 25}<br>Danh sách hiển thị:<br>1. An - 20 tuổi<br>2. Binh - 25 tuổi | Lưu trữ và duyệt in Dictionary |
| **TC49_02** | Invalid (n < 1) | n = 0 | Số lượng khách hàng phải >= 1! | Kiểm tra điều kiện số lượng khách hàng |

### Bài 50: Nhập số nguyên dương n (n >= 1) và in ra tam giác số theo quy luật.
- **Tệp mã nguồn:** `Bài 50_1.py, Bài 50_2.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC50_01** | Normal (n = 4) | n = 4 | 1<br>1 2<br>1 2 3<br>1 2 3 4 | In tam giác số 4 tầng chuẩn quy luật |
| **TC50_02** | Boundary (n = 1) | n = 1 | 1 | In 1 tầng |
| **TC50_03** | Invalid (n <= 0) | n = -1 | Vui lòng nhập n >= 1! | Bắt lỗi n không dương |

### Bài 51: Nhập số nguyên dương n, thực hiện đảo ngược thứ tự các chữ số của n và hiển thị kết quả.
- **Tệp mã nguồn:** `Bài 51_1.py, Bài 51_2.py, Bài 51_3.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC51_01** | Normal | n = 12345 | Số đảo ngược của 12345 là: 54321 | Đảo ngược số nguyên thông thường |
| **TC51_02** | Boundary (Tận cùng bằng 0) | n = 1200 | Số đảo ngược là: 21 (hoặc '0021' tùy định dạng chuỗi) | Xử lý số có chữ số 0 ở cuối |
| **TC51_03** | Boundary (1 chữ số) | n = 7 | Số đảo ngược là: 7 | Số có 1 chữ số giữ nguyên |

### Bài 52: Nhập 3 số thực a, b, c. Xây dựng hàm find_max(a, b, c) trả về và hiển thị số lớn nhất.
- **Tệp mã nguồn:** `Bài 52_1.py đến Bài 52_4.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC52_01** | Normal | a = 12.5, b = 25.8, c = 18.2 | find_max(12.5, 25.8, 18.2) = 25.8 | Số lớn nhất ở vị trí giữa |
| **TC52_02** | Normal (Số âm) | a = -10.0, b = -3.5, c = -15.2 | find_max(-10.0, -3.5, -15.2) = -3.5 | Tìm Max giữa các số âm |
| **TC52_03** | Special (3 số bằng nhau) | a = 7.0, b = 7.0, c = 7.0 | find_max = 7.0 | Cả 3 số bằng nhau |

### Bài 53: Nhập số nguyên dương n >= 1. Xây dựng hàm đệ quy sum_recursive(n) tính tổng S = 1 + 2 + ... + n.
- **Tệp mã nguồn:** `Bài 53_1.py đến Bài 53_4.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC53_01** | Normal | n = 10 | sum_recursive(10) = 55 | Tổng từ 1 đến 10 là 55 |
| **TC53_02** | Boundary (n = 1) | n = 1 | sum_recursive(1) = 1 | Điều kiện dừng cơ sở đệ quy n = 1 |
| **TC53_03** | Invalid (n < 1) | n = 0 | Lỗi: n phải là số nguyên dương >= 1! | Kiểm tra đầu vào không hợp lệ |

### Bài 54: Nhập chuỗi ký tự, xây dựng hàm đếm và hiển thị số lượng nguyên âm và phụ âm (không phân biệt hoa/thường, bỏ qua ký tự khác).
- **Tệp mã nguồn:** `Bài 54_1.py đến Bài 54_4.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC54_01** | Normal | Chuỗi = 'Python Programming' | Nguyên âm: 4 (o, o, a, i)<br>Phụ âm: 13 | Đếm đúng nguyên âm và phụ âm, bỏ qua dấu cách |
| **TC54_02** | Special (Chỉ gồm nguyên âm) | Chuỗi = 'UeOaI' | Nguyên âm: 5<br>Phụ âm: 0 | Kiểm tra toàn bộ nguyên âm hoa thường |
| **TC54_03** | Special (Không có chữ cái) | Chuỗi = '12345 !@#$' | Nguyên âm: 0<br>Phụ âm: 0 | Bỏ qua hoàn toàn số và ký tự đặc biệt |

### Bài 55: Nhập chuỗi text và ký tự ch, đếm số lần ký tự ch xuất hiện trong chuỗi text và hiển thị kết quả.
- **Tệp mã nguồn:** `Bài 55_1.py đến Bài 55_4.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC55_01** | Normal | text = 'lap trinh python', ch = 'p' | Ký tự 'p' xuất hiện 2 lần | Đếm đúng ký tự xuất hiện 2 lần |
| **TC55_02** | Normal (Không xuất hiện) | text = 'hello world', ch = 'z' | Ký tự 'z' xuất hiện 0 lần | Đếm ký tự không có trong chuỗi |
| **TC55_03** | Special (Phân biệt hoa thường) | text = 'Python Programming', ch = 'P' | Ký tự 'P' xuất hiện 2 lần | Kiểm tra tính chính xác theo case |

### Bài 56: Xây dựng hàm is_palindrome(text) kiểm tra chuỗi có phải là chuỗi đối xứng (đọc xuôi ngược giống nhau) hay không.
- **Tệp mã nguồn:** `Bài 56_1.py đến Bài 56_4.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC56_01** | Normal (Là Palindrome) | text = 'radar' | 'radar' là chuỗi Palindrome (True) | Đọc xuôi ngược đều là radar |
| **TC56_02** | Normal (Không là Palindrome) | text = 'python' | 'python' không phải là chuỗi Palindrome (False) | Đọc xuôi khác đọc ngược |
| **TC56_03** | Boundary (1 ký tự) | text = 'a' | 'a' là chuỗi Palindrome (True) | Chuỗi 1 ký tự luôn đối xứng |

### Bài 57: Nhập số lượng n và n số nguyên lưu vào List. Tìm phần tử lớn nhất, nhỏ nhất và hiển thị danh sách cùng kết quả.
- **Tệp mã nguồn:** `Bài 57_1.py đến Bài 57_4.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC57_01** | Normal | n = 5<br>List = [12, -4, 30, 8, -15] | Danh sách: [12, -4, 30, 8, -15]<br>Phần tử lớn nhất: 30<br>Phần tử nhỏ nhất: -15 | Tìm Max/Min trong List số nguyên |
| **TC57_02** | Boundary (n = 1) | n = 1<br>List = [99] | Danh sách: [99]<br>Max = 99, Min = 99 | Mảng 1 phần tử |
| **TC57_03** | Invalid (n <= 0) | n = -3 | Số lượng phần tử n phải lớn hơn 0! | Bắt lỗi số lượng phần tử không hợp lệ |

### Bài 58: Quản lý thông tin sinh viên bằng List các Tuple (name, score). Nhập số lượng n, nhập tên và điểm từng sinh viên và hiển thị danh sách.
- **Tệp mã nguồn:** `Bài 58_1.py đến Bài 58_5.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC58_01** | Normal | n = 2<br>SV1: 'Nguyen Van A', 8.5<br>SV2: 'Tran Thi B', 9.0 | Danh sách sinh viên:<br>1. Nguyen Van A - Điểm: 8.5<br>2. Tran Thi B - Điểm: 9.0 | Lưu trữ List of Tuples [('Nguyen Van A', 8.5), ('Tran Thi B', 9.0)] |
| **TC58_02** | Invalid (Điểm không hợp lệ) | n = 1<br>SV1: 'Le C', 11.0 | Điểm sinh viên phải từ 0 đến 10! | Kiểm tra ràng buộc điểm |
| **TC58_03** | Invalid (n < 1) | n = 0 | Số lượng sinh viên phải >= 1! | Bắt lỗi n < 1 |

### Bài 59: Quản lý thông tin sản phẩm bằng Dictionary {Tên: Giá}. Hiển thị danh sách sản phẩm và tìm sản phẩm có giá bán cao nhất.
- **Tệp mã nguồn:** `Bài 59_1.py đến Bài 59_5.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC59_01** | Normal | n = 3<br>SP1: 'Laptop', 15000000<br>SP2: 'Chuot', 300000<br>SP3: 'Ban phim', 800000 | Danh sách sản phẩm:<br>- Laptop: 15,000,000 VND<br>- Chuot: 300,000 VND<br>- Ban phim: 800,000 VND<br>Sản phẩm có giá cao nhất: Laptop (15,000,000 VND) | Tìm Max theo Value trong Dictionary |
| **TC59_02** | Invalid (Giá bán âm) | n = 1<br>SP1: 'Tai nghe', -50000 | Giá bán sản phẩm phải >= 0! | Kiểm tra dữ liệu giá tiền không âm |

### Bài 60: Quản lý nhân viên: Nhập thông tin (tên, lương), ghi vào tệp employees.txt theo định dạng Name,Salary. Sau đó đọc lại tệp, hiển thị danh sách và đếm số nhân viên có lương >= 10000.
- **Tệp mã nguồn:** `Bài 60_1.py đến Bài 60_5.py`

| Mã TC | Phân loại | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Expected Output) | Mục đích kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| **TC60_01** | Normal (Ghi và đọc file) | n = 3<br>NV1: 'John', 12000<br>NV2: 'Alice', 9500<br>NV3: 'Bob', 15000 | File employees.txt:<br>John,12000<br>Alice,9500<br>Bob,15000<br><br>Danh sách đọc từ file:<br>1. John - 12000<br>2. Alice - 9500<br>3. Bob - 15000<br>Số nhân viên có lương >= 10000: 2 (John, Bob) | Kiểm tra ghi file, đọc file CSV và lọc điều kiện lương >= 10000 |
| **TC60_02** | Boundary (Lương đúng 10000) | NV1: 'David', 10000 | Số nhân viên lương >= 10000: 1 | Kiểm tra điều kiện biên >= 10000 |
| **TC60_03** | Normal (Không ai đủ điều kiện) | NV1: 'Peter', 8000<br>NV2: 'Mary', 7500 | Số nhân viên có lương >= 10000: 0 | Không có nhân viên nào lương >= 10000 |

---
