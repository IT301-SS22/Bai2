# Phân tích và thiết kế — Vinasun Fare CLI (IT301 Session 20 TH04)

## 1. Input / Output của từng chức năng (trường hợp thường và các bẫy)

| Chức năng | Input | Output thường | Xử lý bẫy (Edge cases) |
| :--- | :--- | :--- | :--- |
| **1. Xem bảng cước** | Không nhập | In 4 bậc của loại xe hiện tại | Phản ánh đúng loại xe đang chọn (mặc định 4 chỗ) |
| **2. Chọn loại xe** | Menu phụ `4` hoặc `7` | `Đang tính cho xe <4/7> chỗ` | Nhập sai báo `Lỗi: Loại xe phải là 4 hoặc 7`, lặp lại menu phụ |
| **3. Tính cước một chuyến** | Quãng đường km (`0.1..999.9`, tối đa 1 số lẻ) | `<km> km | bậc <b> | <cước>` | Đúng ngưỡng `1.0`, `10.0`, `30.0` thuộc bậc dưới; `0`, `1000`, `12.55`, `1,5`, `5.`, chữ báo lỗi |
| **4. Tính cước nhiều chuyến** | Chuỗi ngăn bởi `;` | Từng chuyến + `Tổng <n> chuyến: <cước>` | Rỗng báo `Chưa nhập chuyến nào`; 1 chuyến sai báo `Chuyến thứ <k>: <lỗi>` và không in tổng |
| **5. Thoát** | Chọn `5` | Dừng chương trình | Không văng lỗi |

## 2. Chọn `bisect_left` hay `bisect_right` cho quy tắc "đến"

Với quy tắc **"đến X km thuộc bậc dưới"** (tức `tenths <= LIMIT` thì vẫn thuộc bậc hiện tại), ta dùng **`bisect_left(LIMITS, tenths)`**.

| Quãng đường (km) | `tenths` | `bisect_left` -> bậc | `bisect_right` -> bậc |
| :---: | :---: | :---: | :---: |
| `1.0` | `10` | `1` | `2` |
| `1.1` | `11` | `2` | `2` |
| `10.0` | `100` | `2` | `3` |
| `10.1` | `101` | `3` | `3` |
| `30.0` | `300` | `3` | `4` |
| `30.1` | `301` | `4` | `4` |

## 3. Giải thuật tính cước lũy tiến & chạy tay 12.5 km (xe 4 chỗ)

- Tách quãng đường theo từng đoạn ngưỡng `[0, 10]`, `(10, 100]`, `(100, 300]`, `(300, +inf)` theo đơn vị `0.1 km`, nhân đơn giá từng bậc rồi chia nguyên cho `10`.
- **Chạy tay `12.5 km` (`125` tenths):**
  - Bậc 1: `10 * 12000 = 120000`
  - Bậc 2: `90 * 15800 = 1422000`
  - Bậc 3: `25 * 13600 = 340000`
  - Tổng trước chia 10: `1882000` -> `1882000 // 10 = 188200` (`188.200đ`), bậc `3`.
- **Lý do lưu theo `0.1 km`:** Tránh sai số biểu diễn nhị phân của số thực (`float`) khi cộng dồn và so sánh ngưỡng.

## 4. Bảo trì khi thêm bậc mới & Big-O
- Khi thêm bậc mới, chỉ cần thêm ngưỡng vào `LIMITS` và đơn giá vào `RATES[seats]` (không cần sửa chuỗi `if ... elif` rải rác).
- **Big-O tra bậc (`tier_of`):** $O(\log m)$ với $m = 	ext{len}(LIMITS)$ (thực tế $O(1)$ vì số bậc cố định).
