"""Chương trình menu: Vinamilk Pallet Planner CLI."""
from xep_pallet import (ways, count_calls, layouts, measure, parse_length)

MENU = """===== VINAMILK BÌNH DƯƠNG - XẾP PALLET =====
1. Số cách xếp một dãy kệ
2. Số lời gọi của bản không nhớ
3. Liệt kê các cách xếp
4. Đo bản không nhớ và bản lru_cache
5. Thoát"""


def ask_length(max_n):
    """Hỏi chiều dài; trả về số nguyên hợp lệ hoặc None (đã in lỗi)."""
    value = parse_length(input("Chiều dài dãy kệ (m): "), max_n)
    if value is None:
        print(f"Lỗi: Chiều dài phải là số nguyên từ 1 đến {max_n} mét")
    return value


def chuc_nang_1():
    n = ask_length(1000)
    if n is None:
        return
    so_cach = ways(n)
    cach_tinh = "lru_cache" if n <= 400 else "vòng lặp"
    text = str(so_cach)
    if len(text) > 30:
        text = f"số có {len(text)} chữ số"
    print(f"Dãy {n} m có {text} cách xếp (tính bằng {cach_tinh}).")


def chuc_nang_2():
    n = ask_length(30)
    if n is None:
        return
    print(f"Bản không nhớ tính dãy {n} m cần {count_calls(n)} lời gọi.")


def chuc_nang_3():
    n = ask_length(8)
    if n is None:
        return
    ds = layouts(n)
    print(f"Dãy {n} m có {len(ds)} cách xếp:")
    for i, cach in enumerate(ds, 1):
        print(f"{i}. " + " + ".join(str(p) for p in cach))


def chuc_nang_4():
    print("n | không nhớ (ms) | lru_cache (ms)")
    for n in (20, 24, 28):
        naive_ms, cached_ms = measure(n)
        print(f"{n} | {naive_ms:.1f} | {cached_ms:.3f}")


def main():
    actions = {"1": chuc_nang_1, "2": chuc_nang_2,
               "3": chuc_nang_3, "4": chuc_nang_4}
    print(MENU)
    while True:
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "5":
                print("Tạm biệt!")
                break
            if choice in actions:
                actions[choice]()
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except EOFError:
            break
        except Exception as loi:  # không dừng chương trình vì bất kỳ lỗi nào
            print(f"Lỗi: {loi}")
        print()


if __name__ == "__main__":
    main()
