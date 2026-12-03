"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""


from functools import lru_cache


@lru_cache(maxsize=None)
def _choose_recursive(n, k):
    """Đệ quy theo hai trường hợp chọn/không chọn hộp cuối.
    Thời gian O(n*k) trạng thái; bộ nhớ O(n*k) cho cache và O(n) call stack.
    """
    if k == 0 or k == n:
        return 1

    return _choose_recursive(n - 1, k - 1) + _choose_recursive(n - 1, k)


def choose_count_v1(n, k):
    """Đếm bằng đệ quy có ghi nhớ (memoization).
    Thời gian O(n*k); bộ nhớ phụ O(n*k) cho cache và tối đa O(n) call stack.
    """
    if n < 0 or k < 0 or k > n:
        return 0

    # Dùng tính đối xứng C(n,k) = C(n,n-k) để chuẩn hóa trạng thái đầu.
    k = min(k, n - k)
    return _choose_recursive(n, k)


def choose_count_v2(n, k):
    """Đếm bằng công thức nhân-chia nguyên, không dùng số thực.
    Thời gian O(min(k,n-k)); bộ nhớ phụ O(1).
    """
    if n < 0 or k < 0 or k > n:
        return 0

    # Tính đối xứng giúp số vòng lặp không vượt quá n/2.
    k = min(k, n - k)
    result = 1

    for index in range(1, k + 1):
        # Phép chia ở mỗi bước là chia hết, giữ kết quả nguyên chính xác.
        result = result * (n - k + index) // index

    return result


@lru_cache(maxsize=None)
def prize_message(n, k):
    """Tạo thông báo; dùng v2 vì nhanh, O(min(k,n-k)) thời gian và O(1) bộ nhớ phụ."""
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."

    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."

    ways = choose_count_v2(n, k)
    return f"Có {ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
