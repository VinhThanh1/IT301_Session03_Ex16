# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào | Kết quả |
|---|---|---|
| `choose_count_v1(n, k)` | Hai số nguyên | Số cách chọn; trả `0` nếu `n < 0`, `k < 0` hoặc `k > n`; trả `1` nếu `k = 0` hoặc `k = n` |
| `choose_count_v2(n, k)` | Hai số nguyên | Kết quả giống v1, xử lý các trường hợp biên như v1 |
| `prize_message(n, k)` | Hai số nguyên | Trả thông báo số cách chọn; `n <= 0` hoặc `k <= 0` thì báo dữ liệu không hợp lệ; `k > n` thì báo không đủ ô |

Hai hàm đếm dùng số nguyên nên không mất độ chính xác với kết quả lớn. Riêng `prize_message`, `k = 0` là dữ liệu không hợp lệ theo yêu cầu trò chơi.

## 2. Giải pháp 1 — Đệ quy có ghi nhớ

**Ý tưởng:** Xét hộp cuối: chọn hộp đó hoặc không chọn. Dùng `lru_cache` để tránh tính lại trạng thái.

**Ví dụ:** `C(5,2) = C(4,1) + C(4,2) = 4 + 6 = 10`.

**Mã giả:**
```text
CHOOSE(n, k):
    nếu k = 0 hoặc k = n: trả 1
    trả CHOOSE(n-1, k-1) + CHOOSE(n-1, k)
```

**Ba câu hỏi đệ quy:**
1. Cơ sở: `k = 0` hoặc `k = n`, kết quả là 1.
2. Bài toán nhỏ hơn: hai lời gọi đều giảm `n` đi 1.
3. Ghép kết quả: cộng hai trường hợp chọn và không chọn hộp cuối.

Độ sâu call stack tối đa khoảng `n` khung. Sau khi chuẩn hóa `k = min(k,n-k)`, cache lưu tối đa `O(n*k)` trạng thái.

## 3. Giải pháp 2 — Nhân chia nguyên

**Ý tưởng:** Dùng tính đối xứng `C(n,k) = C(n,n-k)`, sau đó tính lần lượt bằng phép nhân và chia nguyên. Không dùng số thực và không cần đệ quy.

**Ví dụ:** Với `C(5,2)`: bắt đầu `result=1`; lần lượt `1*4//1=4`, `4*5//2=10`.

**Mã giả:**
```text
CHOOSE(n, k):
    nếu n < 0 hoặc k < 0 hoặc k > n: trả 0
    k = min(k, n-k)
    result = 1
    với i từ 1 đến k:
        result = result * (n-k+i) // i
    trả result
```

Không có call stack đệ quy. Vòng lặp dừng sau `k` bước; mỗi bước cập nhật kết quả bằng phép nhân-chia nguyên.

## 4. Đo thời gian và số lời gọi

Đo bằng `timeit`, lấy thời gian trung bình mỗi lần gọi, chọn kết quả tốt nhất trong 5 lượt. Cache của v1 được xóa trước mỗi lần đo. Số lời gọi v1 gồm cache miss và cache hit; v2 là số bước lặp.

| n chọn k | GP1 (giây) | GP2 (giây) | Lời gọi GP1 | Bước GP2 |
|---|---:|---:|---:|---:|
| 16 chọn 8 | 0.000011207 | 0.000000475 | 129 | 8 |
| 18 chọn 9 | 0.000014506 | 0.000000515 | 163 | 9 |
| 20 chọn 10 | 0.000017886 | 0.000000577 | 201 | 10 |
| 22 chọn 11 | 0.000021595 | 0.000000600 | 243 | 11 |

**Môi trường đo:** Python 3.13.5; Linux x86_64.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian | `O(n*k)` trạng thái | `O(min(k,n-k))` |
| Bộ nhớ phụ | `O(n*k)` cache, `O(n)` call stack | `O(1)` |
| Kết quả đo | Chậm hơn trong các lần đo | Nhanh hơn rõ rệt |
| Dễ đọc, bảo trì | Công thức dễ hiểu nhưng cần cache và đệ quy | Vòng lặp ngắn, cần chú thích công thức |
| Phù hợp | Tốt để minh họa đệ quy | Tốt cho dữ liệu lớn và giới hạn 2 giây |

**Lựa chọn:** Dùng giải pháp 2 trong `prize_message` vì nhanh hơn, ít bộ nhớ và không có nguy cơ `RecursionError`.

## 6. Chạy tay với 5 hộp chọn 2

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | `C(5,2)` tách thành `C(4,1)` và `C(4,2)` | `result = 1` |
| 2 | `C(4,1) = 1 + 3 = 4` | `i=1`: `1*4//1 = 4` |
| 3 | `C(4,2) = 3 + 3 = 6` | `i=2`: `4*5//2 = 10` |
| 4 | `C(5,2) = 4 + 6 = 10` | Kết quả `10` |

**Bài toán con lặp và số lời gọi:**
- GP1: `C(3,1)` và `C(2,1)` gặp lại ở nhánh khác; cache giúp không tính lại. Với `C(5,2)`, có 11 cache miss và 2 cache hit, tổng 13 lần gọi helper.
- GP2: không có bài toán con lặp; chỉ có 2 bước cập nhật.
