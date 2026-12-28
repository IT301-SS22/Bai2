import bisect
import re

LIMITS = [10, 100, 300]  # Ngưỡng bậc theo đơn vị 0.1 km: 1.0 km, 10.0 km, 30.0 km

RATES = {
    4: [12_000, 15_800, 13_600, 11_000],  # Xe 4 chỗ (đồng/km)
    7: [14_000, 17_500, 15_200, 12_500],  # Xe 7 chỗ (đồng/km)
}


def tier_of(tenths_km):
    """Tra bậc (1..4) cho quãng đường tính theo 0.1 km bằng bisect_left (không if/for/while)."""
    return bisect.bisect_left(LIMITS, tenths_km) + 1


def parse_distance_tenths(raw):
    """Chuyển chuỗi km (tối đa 1 chữ số thập phân, 0.1..999.9) sang đơn vị 0.1 km; sai trả None."""
    text = str(raw).strip()
    if not re.fullmatch(r"\d+(?:\.\d)?", text):
        return None
    if "." in text:
        whole, frac = text.split(".")
        tenths = int(whole) * 10 + int(frac)
    else:
        tenths = int(text) * 10
    if 1 <= tenths <= 9999:
        return tenths
    return None


def format_vnd(amount):
    """Định dạng số tiền VND theo dấu chấm và hậu tố đ."""
    return f"{int(amount):,}".replace(",", ".") + "đ"


def format_tenths_km(tenths):
    """Định dạng quãng đường 0.1 km thành chuỗi 1 chữ số thập phân."""
    return f"{tenths / 10:.1f}"


def compute_fare_tenths(tenths_km, seats=4):
    """Tính cước lũy tiến theo đơn vị 0.1 km; trả về (tier, total_fare)."""
    rates = RATES[seats]
    tier = tier_of(tenths_km)

    seg1 = min(tenths_km, LIMITS[0])
    seg2 = max(0, min(tenths_km, LIMITS[1]) - LIMITS[0])
    seg3 = max(0, min(tenths_km, LIMITS[2]) - LIMITS[1])
    seg4 = max(0, tenths_km - LIMITS[2])

    total = (
        seg1 * rates[0]
        + seg2 * rates[1]
        + seg3 * rates[2]
        + seg4 * rates[3]
    ) // 10
    return tier, total


def compute_batch_fares(raw_batch, seats=4):
    """Tính cước nhiều chuyến phân tách bởi dấu chấm phẩy; lỗi thì trả về (None, thông_báo_lỗi)."""
    parts = [p.strip() for p in str(raw_batch).split(";")]
    non_empty = [p for p in parts if p != ""]
    if not non_empty:
        return None, "Chưa nhập chuyến nào"

    items = []
    total_fare = 0
    for idx, token in enumerate(non_empty, start=1):
        tenths = parse_distance_tenths(token)
        if tenths is None:
            return None, f"Chuyến thứ {idx}: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
        tier, fare = compute_fare_tenths(tenths, seats)
        total_fare += fare
        items.append((tenths, tier, fare))

    return (items, total_fare), None
