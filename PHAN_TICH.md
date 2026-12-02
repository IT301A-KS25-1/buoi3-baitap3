# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | Lựa chọn cách xem (`str`), số hành khách `k` (`str`, chuyển thành `int`) | In toàn bộ danh sách, `k` hành khách đầu hoặc `k` hành khách cuối | `Lỗi: Số hành khách phải là số nguyên dương`; `Lựa chọn không hợp lệ.` |
| 2 | Mã đặt chỗ (`str`), họ tên (`str`), hành lý (`str`, chuyển thành `int`) | Thêm hành khách vào đúng vị trí, in vị trí check-in | `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`; `Lỗi: Mã đặt chỗ <MÃ> đã check-in`; `Lỗi: Họ tên không được để trống`; `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg` |
| 3 (2 cách tìm) | Lựa chọn cách tìm (`str`), mã đặt chỗ (`str`) | In thông tin hành khách nếu tìm thấy, kèm số lần so sánh mã | `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`; `Lựa chọn không hợp lệ.`; nếu không tìm thấy thì in `không có <MÃ>` |
| 4 | Không có dữ liệu nhập | In tổng kg hành lý và số hành khách có hành lý vượt 20 kg | Không có |
| Menu chính, menu phụ | Lựa chọn menu (`str`) | Thực hiện chức năng tương ứng từ 1 đến 5 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` hoặc `Lựa chọn không hợp lệ.` |

**Quy định dữ liệu:**
- Mã đặt chỗ gồm đúng 2 chữ cái và 3 chữ số, ví dụ: `AB123`.
- Họ tên không được để trống.
- Hành lý phải là số nguyên từ 0 đến 40 kg.
- Số lượng hành khách cần xem phải là số nguyên dương.

## 2. Luồng chương trình

1. Chương trình bắt đầu tại hàm `main()`.
2. Gọi `make_passengers()` để tạo danh sách hành khách ban đầu.
3. Hiển thị menu chính gồm 5 chức năng:
   - Chọn 1: Xem danh sách hành khách.
   - Chọn 2: Check-in hành khách.
   - Chọn 3: Tra cứu mã đặt chỗ.
   - Chọn 4: Thống kê hành lý.
   - Chọn 5: Thoát chương trình.
4. Nếu chọn chức năng 1, chương trình hiển thị menu phụ:
   - Chọn 1: Xem toàn bộ danh sách.
   - Chọn 2: Xem `k` hành khách đầu tiên.
   - Chọn 3: Xem `k` hành khách cuối cùng.
5. Nếu chọn chức năng 2, chương trình yêu cầu nhập mã đặt chỗ, họ tên và số kg hành lý. Sau đó kiểm tra dữ liệu:
   - Nếu hợp lệ, thêm hành khách vào đúng vị trí để danh sách vẫn tăng dần theo mã.
   - Nếu không hợp lệ, in thông báo lỗi và giữ nguyên danh sách.
6. Nếu chọn chức năng 3, chương trình hiển thị menu phụ:
   - Chọn 1: Tìm kiếm tuần tự từ đầu đến cuối danh sách.
   - Chọn 2: Tìm kiếm có dừng sớm khi gặp mã lớn hơn mã cần tìm.
   - In kết quả tìm kiếm và số lần so sánh mã.
7. Nếu chọn chức năng 4, chương trình tính tổng kg hành lý và đếm số hành khách có hành lý vượt 20 kg.
8. Nếu chọn chức năng 5, chương trình in lời chào kết thúc và thoát.
9. Nếu nhập lựa chọn không hợp lệ, chương trình thông báo lỗi và tiếp tục hiển thị menu.

## 3. Số lần so sánh của hai cách tìm

Danh sách hành khách ban đầu được sắp xếp tăng dần theo mã:

`AB123 → BK207 → CK310 → DN452 → HV518 → QT609`

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---:|---:|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

**Nhận xét:**

- `DN452`: Cả hai cách đều tìm thấy ở vị trí thứ 4 nên có 4 lần so sánh.
- `CA000`: Tìm tuần tự kiểm tra hết 6 hành khách. Tìm có dừng sớm gặp `CK310` lớn hơn `CA000` ở lần so sánh thứ 3 nên dừng.
- `AA000`: Tìm tuần tự kiểm tra hết 6 hành khách. Tìm có dừng sớm gặp `AB123` lớn hơn `AA000` ngay lần đầu nên dừng.
- `ZZ999`: Mã cần tìm lớn hơn tất cả mã trong danh sách nên cả hai cách đều phải kiểm tra đủ 6 hành khách.

**Nhận xét và Big-O:**

- Tìm tuần tự: Trường hợp tốt nhất là `O(1)`, trường hợp xấu nhất là `O(n)`.
- Tìm có dừng sớm: Trường hợp tốt nhất là `O(1)`, trường hợp xấu nhất vẫn là `O(n)`.
- Tìm có dừng sớm tận dụng danh sách đã sắp xếp để dừng ngay khi gặp mã lớn hơn mã cần tìm. Vì vậy, cách này có thể giảm số lần so sánh so với tìm tuần tự.
- Tuy nhiên, trong trường hợp xấu nhất, cả hai cách tìm đều có độ phức tạp `O(n)`.

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

**Chi phí check-in giữ thứ tự:**

Khi thêm một hành khách mới, chương trình thực hiện các bước:

1. Duyệt danh sách để kiểm tra mã đặt chỗ đã tồn tại hay chưa: `O(n)`.
2. Tìm vị trí cần chèn để giữ danh sách tăng dần theo mã: `O(n)`.
3. Sử dụng `insert()` để chèn hành khách. Các phần tử phía sau vị trí chèn phải dịch chuyển: `O(n)` trong trường hợp xấu nhất.

Vì vậy, tổng độ phức tạp thời gian của thao tác check-in là `O(n)`.

**Bộ nhớ phụ của thống kê:**

Hàm `baggage_stats()` sử dụng hai biến:
- `total_kg`: lưu tổng số kg hành lý.
- `over_limit`: đếm số hành khách có hành lý vượt quá 20 kg.

Chương trình chỉ duyệt danh sách một lần và cập nhật trực tiếp hai biến trên, không tạo danh sách phụ.

- Độ phức tạp thời gian: `O(n)`.
- Độ phức tạp bộ nhớ phụ: `O(1)`.

