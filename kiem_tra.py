import subprocess
import sys
import time
from cuoc_taxi import (
    tier_of,
    parse_distance_tenths,
    compute_fare_tenths,
    compute_batch_fares,
)


def test_1_thresholds_and_invalid_inputs():
    assert tier_of(10) == 1
    assert tier_of(11) == 2
    assert tier_of(100) == 2
    assert tier_of(101) == 3
    assert tier_of(300) == 3
    assert tier_of(301) == 4

    for bad in ["0", "1000", "12.55", "1,5", "5.", "abc", "-1"]:
        assert parse_distance_tenths(bad) is None
    print("ĐẠT Mục 1: Ngưỡng bậc và kiểm tra đầu vào sai")


def test_2_progressive_fares_4_seats():
    assert compute_fare_tenths(100, 4) == (2, 154_200)
    assert compute_fare_tenths(101, 4) == (3, 155_560)
    assert compute_fare_tenths(125, 4) == (3, 188_200)
    print("ĐẠT Mục 2: Cước lũy tiến xe 4 chỗ")


def test_3_batch_and_100k_perf():
    res, err = compute_batch_fares("12.5; 0.8; 31", 4)
    assert err is None
    items, total = res
    assert len(items) == 3
    assert total == 635000

    res_bad, err_bad = compute_batch_fares("12.5; 12.55; 31", 4)
    assert res_bad is None
    assert err_bad.startswith("Chuyến thứ 2:")

    _, err_empty = compute_batch_fares("   ", 4)
    assert err_empty == "Chưa nhập chuyến nào"

    start = time.perf_counter()
    for i in range(100_000):
        tier_of((i % 9999) + 1)
    elapsed = time.perf_counter() - start
    assert elapsed < 2.0, f"Quá chậm: {elapsed:.3f}s"
    print(f"ĐẠT Mục 3: Batch + bẫy chuyến sai + 100.000 lượt ({elapsed:.4f}s)")


def test_4_cli_interaction():
    inputs = "\n".join([
        "1",
        "3", "12.5",
        "3", "10",
        "3", "12.55",
        "4", "12.5; 0.8; 31",
        "4", "12.5; 12.55; 31",
        "2", "9", "7",
        "9",
        "5",
    ]) + "\n"
    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=inputs,
        text=True,
        capture_output=True,
        encoding="utf-8",
    )
    out = proc.stdout
    assert "Bậc 1 (đến 1.0 km): 12.000đ/km" in out
    assert "12.5 km | bậc 3 | 188.200đ" in out
    assert "10.0 km | bậc 2 | 154.200đ" in out
    assert "Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân" in out
    assert "Tổng 3 chuyến:" in out
    assert "Lỗi: Chuyến thứ 2:" in out
    assert "Lỗi: Loại xe phải là 4 hoặc 7" in out
    assert "Đang tính cho xe 7 chỗ" in out
    assert "Lỗi: Lựa chọn phải từ 1 đến 5" in out
    print("ĐẠT Mục 4: Chạy CLI main.py đầy đủ thông báo")


if __name__ == "__main__":
    test_1_thresholds_and_invalid_inputs()
    test_2_progressive_fares_4_seats()
    test_3_batch_and_100k_perf()
    test_4_cli_interaction()
