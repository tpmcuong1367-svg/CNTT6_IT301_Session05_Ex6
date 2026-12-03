# PHÂN TÍCH – Vinamilk Pallet Planner CLI

## 1. Input / Output từng chức năng

| CN | Input | Output thường | Bẫy |
|----|-------|---------------|-----|
| 1 | n nguyên 1–1000 | `Dãy n m có <số> cách xếp (tính bằng lru_cache / vòng lặp).` Quá 30 chữ số → `số có <k> chữ số` | n ngoài 1–1000 hoặc không phải số nguyên → `Lỗi: Chiều dài phải là số nguyên từ 1 đến 1000 mét`. n=1→1, n=2→2; n=1000 → 209 chữ số, dùng vòng lặp (n>400) nên không RecursionError, chạy < 1 ms |
| 2 | n nguyên 1–30 | Số lời gọi của `ways_naive(n)` (tự đếm, không chạy `ways_naive`) | Ngoài 1–30 / không phải số → lỗi "…từ 1 đến 30 mét". `count_calls(1)=count_calls(2)=1` |
| 3 | n nguyên 1–8 | Danh sách các cách, pallet 1 m trước. n=8 → đúng 34 cách, không trùng | Ngoài 1–8 / không phải số → lỗi "…từ 1 đến 8 mét" |
| 4 | không | Bảng thời gian n = 20, 24, 28 (cache được xóa trước mỗi lần đo) | – |
| 5 | – | Thoát | Nhập khác 1–5 → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

**Luồng chương trình (mã giả)**
```
in menu
lặp:
    đọc lựa chọn
    nếu "5": thoát
    nếu "1".."4": đọc n -> kiểm tra (parse_length) -> sai: in lỗi, quay lại menu
                   -> đúng: gọi hàm nghiệp vụ, in kết quả
    ngược lại: in "Lựa chọn không hợp lệ..."
    (mọi ngoại lệ bắt lại, không dừng chương trình)
```

## 2. Cây lời gọi của `ways_naive(5)`

```
w(5)
├─ w(4)
│  ├─ w(3)
│  │  ├─ w(2)
│  │  └─ w(1)
│  └─ w(2)
└─ w(3)
   ├─ w(2)
   └─ w(1)
```
Tổng 9 lời gọi. Bị lặp: `w(3)` 2 lần, `w(2)` 3 lần, `w(1)` 2 lần.

**Bảng số lời gọi**

| n | 10 | 20 | 25 | 30 |
|---|----|----|----|----|
| số lời gọi | 109 | 13.529 | 150.049 | 1.664.079 |

Số lời gọi `C(n) = 1 + C(n-1) + C(n-2)` nên n tăng 1 thì số lời gọi tăng khoảng **1,618 lần** (tỉ lệ vàng φ) – tăng theo hàm mũ, O(φⁿ).

## 3. Vì sao `lru_cache` nhanh? Vì sao vẫn RecursionError?

- Bản không nhớ tính lại cùng một `ways(k)` rất nhiều lần. Với `lru_cache`, **mỗi giá trị k chỉ được tính đúng 1 lần**, lần sau lấy từ bộ nhớ → chỉ còn O(n) lời gọi tính thật.
- Nhưng `lru_cache` vẫn là đệ quy: lần gọi đầu `ways_cached(1000)` phải đi sâu 1000 tầng (1000 → 999 → … → 2) trước khi có kết quả đầu tiên, vượt giới hạn đệ quy mặc định (~1000) của Python → `RecursionError`. Vì vậy n > 400 dùng `ways_loop` (vòng lặp, không tốn tầng gọi).

## 4. Bảng số đo chức năng 4 (máy của mình, Python 3)

| n | không nhớ (ms) | lru_cache (ms) |
|---|---------------|----------------|
| 20 | 0.4 | 0.011 |
| 24 | 2.8 | 0.007 |
| 28 | 21.0 | 0.016 |

(Số đo thay đổi theo máy; bạn nên chạy lại và ghi số trên máy mình.) Bản không nhớ tăng ~6,9 lần sau mỗi 4 mét (φ⁴ ≈ 6,85), còn `lru_cache` gần như không đổi.
