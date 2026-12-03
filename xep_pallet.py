"""Các hàm nghiệp vụ cho Vinamilk Pallet Planner (không input/print)."""
import time
from functools import lru_cache


def ways_naive(n):
    """Số cách xếp dãy n mét - đệ quy thuần, không nhớ."""
    if n <= 2:  # trường hợp cơ sở: ways(1) = 1, ways(2) = 2
        return n
    return ways_naive(n - 1) + ways_naive(n - 2)


def count_calls(n):
    """Số lời gọi mà ways_naive(n) sẽ thực hiện (tự đếm bằng đệ quy)."""
    if n <= 2:
        return 1  # lời gọi dừng ở trường hợp cơ sở
    # 1 lời gọi hiện tại + số lời gọi của hai nhánh con
    return 1 + count_calls(n - 1) + count_calls(n - 2)


@lru_cache(maxsize=None)
def ways_cached(n):
    """Số cách xếp - đệ quy có nhớ kết quả bằng lru_cache."""
    if n <= 2:
        return n
    return ways_cached(n - 1) + ways_cached(n - 2)


def ways_loop(n):
    """Số cách xếp - vòng lặp, dùng cho dãy dài (không bị RecursionError)."""
    truoc, sau = 1, 2  # ways(1), ways(2)
    if n == 1:
        return 1
    for _ in range(n - 2):
        truoc, sau = sau, truoc + sau
    return sau


def ways(n):
    """Chọn bản phù hợp: n <= 400 dùng ways_cached, ngược lại ways_loop."""
    if n <= 400:
        return ways_cached(n)
    return ways_loop(n)


def layouts(n):
    """Liệt kê mọi cách xếp dạng danh sách tuple pallet, bắt đầu bằng 1 m trước."""
    if n == 0:
        return [()]
    ket_qua = []
    for pallet in (1, 2):  # thử pallet 1 mét trước, rồi 2 mét
        if n - pallet >= 0:
            for phan_con in layouts(n - pallet):
                ket_qua.append((pallet,) + phan_con)
    return ket_qua


def parse_length(text, max_n):
    """Chuyển chuỗi nhập thành số nguyên 1..max_n; sai thì trả None."""
    try:
        value = int(text.strip())
    except (ValueError, AttributeError):
        return None
    if 1 <= value <= max_n:
        return value
    return None


def measure(n):
    """Trả về (ms bản không nhớ, ms bản lru_cache) cho n; xóa cache trước khi đo."""
    t0 = time.perf_counter()
    ways_naive(n)
    naive_ms = (time.perf_counter() - t0) * 1000
    ways_cached.cache_clear()
    t0 = time.perf_counter()
    ways_cached(n)
    cached_ms = (time.perf_counter() - t0) * 1000
    return naive_ms, cached_ms
