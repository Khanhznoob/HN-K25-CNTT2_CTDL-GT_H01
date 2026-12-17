# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Nguyen Quy Khanh
- **Lớp:** CNTT 2
- **Link repository:** https://github.com/Khanhznoob/HN-K25-CNTT2_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** 3.13

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_don_giat | O(n) | Trong trường hợp xấu nhất phải duyệt qua cả n đơn giặt. |
| loc_trung | O(n²) | Khi mọi mã đều khác nhau, mỗi lần kiểm tra phải quét toàn bộ danh sách kết quả đã tích lũy. |
| goi_het | O(n²) | Mỗi lần `pop(0)` phải dịch các phần tử còn lại sang trái. |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] huy_nhan
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```python
from de_quy import la_doi_xung

la_doi_xung("CC")
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Ở bản ban đầu, hai ký tự của `"CC"` khớp nhau nên lần gọi kế tiếp nhận chuỗi rỗng. Điều kiện dừng chỉ kiểm tra độ dài bằng 1, khiến chương trình truy cập `ma[0]` trên chuỗi rỗng.