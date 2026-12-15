# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 03
- **Họ tên: Lê Thanh Hải** 
- **Lớp: CNTT7** 
- **Link repository:** 
- **Công cụ AI đã dùng:** ChatGPT
- **Link trò chuyện (Share):** 

## 4.6. Thú cưng rời hàng chờ

- [x] roi_hang

Đã hoàn thành phương thức `roi_hang()` trong file `petjoy/hang_doi.py`.

## 4.7. Kiểm thử roi_hang với pytest

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                               [100%]
2 passed in 0.10s
```

Kết quả: Cả 2 bài kiểm thử đều thành công.

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("PJ-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True

TH2. Hàng chỉ có PJ-111, thú cưng đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True

TH3. Hàng PJ-111, PJ-222, PJ-333; thú cưng cuối rời hàng, sau đó thêm PJ-444
   roi_hang trả True; to_list() = ['PJ-111', 'PJ-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm PJ-444: to_list() = ['PJ-111', 'PJ-222', 'PJ-444']; size() = 3; head is None: False; tail is None: False

TH4. Hàng PJ-111, PJ-222; gọi roi_hang("PJ-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['PJ-111', 'PJ-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có |
| TH2. Hàng chỉ có 1 thú cưng, thú cưng đó rời hàng | Đúng | Không có |
| TH3. Thú cưng cuối rời hàng, sau đó thêm 1 thú cưng mới | Đúng | Không có |
| TH4. Mã thú cưng không có trong hàng | Đúng | Không có |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do |
|---|---|---|
| Tìm node có giá trị value | O(n) | Phải duyệt lần lượt các node trong hàng để tìm node cần xóa. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần cập nhật các con trỏ liên quan để loại bỏ node. |

**Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?**

Không giảm, độ phức tạp tổng thể vẫn là O(n) vì vẫn phải duyệt qua các node để tìm thú cưng cần xóa. Danh sách liên kết đôi chỉ giúp thao tác xóa node thuận tiện hơn khi đã tìm được node đó.