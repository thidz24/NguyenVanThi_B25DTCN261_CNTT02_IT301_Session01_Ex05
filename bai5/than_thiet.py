import sys
import time

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def _normalize_buyers(buyers):
    return [buyer.strip().upper() for buyer in buyers]


def loyal_customers(buyers, min_orders):
    """Bản sửa giữ cách đếm bằng list.count()."""
    normalized_buyers = _normalize_buyers(buyers)
    result = []
    for buyer in normalized_buyers:
        if normalized_buyers.count(buyer) >= min_orders and buyer not in result:
            result.append(buyer)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Đếm nhanh bằng cách sắp xếp bản sao, không dùng set/dict."""
    normalized_buyers = _normalize_buyers(buyers)
    normalized_buyers.sort()
    result = []
    index = 0
    while index < len(normalized_buyers):
        end = index + 1
        while end < len(normalized_buyers) and normalized_buyers[end] == normalized_buyers[index]:
            end += 1
        if end - index >= min_orders:
            result.append(normalized_buyers[index])
        index = end
    return result


def _run_checks():
    test_cases = [
        ("Đúng ngưỡng", ["KH01", "KH02", "KH01"], 2),
        ("Viết thường và khoảng trắng", ["KH03", "kh03 ", " KH03"], 3),
        ("Kết quả phải sắp xếp", ["KH09", "KH02", "KH09", "KH02"], 1),
        ("Kết hợp các lỗi", ["kh02", "KH01 ", "KH02", "kh01"], 2),
        ("Danh sách rỗng", [], 1),
    ]
    for label, buyers, minimum in test_cases:
        expected = loyal_customers(buyers, minimum)
        print(f"{label}: {expected} | nhanh: {loyal_customers_fast(buyers, minimum)}")

    large_buyers = [f"KH{index:05d}" for index in range(25_000) for _ in range(2)]
    start = time.perf_counter()
    slow_result = loyal_customers(large_buyers, 2)
    slow_time = time.perf_counter() - start
    start = time.perf_counter()
    fast_result = loyal_customers_fast(large_buyers, 2)
    fast_time = time.perf_counter() - start
    print(f"50.000 đơn - bản count(): {len(slow_result)} khách, {slow_time:.3f} giây")
    print(f"50.000 đơn - bản sắp xếp: {len(fast_result)} khách, {fast_time:.3f} giây")


if __name__ == "__main__":
    _run_checks()
