# Mod Vỏ Siêu Nhẹ OP1 8k Lục Giác cho VXE R1 Pro / R1 SE (Bộ Mô-Đun + Có Nút Hông)

Bộ kit in 3D tối ưu trọng lượng gồm vỏ trên, khung đáy xương hở (skeletal base) và ngàm giữ thấu kính cảm biến kẹp từ dưới lên, giúp chuyển đổi mạch **VXE R1 Pro** hoặc **VXE R1 SE** sang dáng chuột **Endgame Gear OP1 8k** (`118.6 × 60.5 × 37.3 mm`, khoét lỗ lục giác bo góc giảm trọng lượng). Cả hai dòng mạch dùng chung **2 tùy chọn vỏ trên**, ghép với bộ khung đáy + ngàm lens tương ứng từng mạch:
- **`op1_hex_shell`** — Phiên bản siêu nhẹ tối giản (lược bỏ nút hông).
- **`op1_hex_shell_sidebuttons`** — Phiên bản có sẵn trụ bắt mạch phụ nút hông VXE R1 (`Z = 23.50 mm`) cùng **hai lẫy bấm ngón cái MB4/MB5 bản lề đối xứng, uốn cong theo vòm thân OP1**.

> **Lưu ý tương thích R1 Pro / R1 SE / R1S:** **R1 Pro** và **R1 SE** dùng chung lỗ ốc trước (`+8.43, -17.17`) và dùng chung vỏ trên, **nhưng** khác tọa độ 2 lỗ ốc PCB sau (`Y = +12.11` ở Pro so với `+14.11` ở SE) và khác kích thước/độ cao thấu kính quang học (`Z = 2.20` Pro so với `3.20` SE) — hãy chọn đúng cặp khung đáy + ngàm lens tương ứng ở bảng dưới. Cả 2 khung đáy đều **không** lắp cho VXE R1S (do ốc trước của R1S lệch lên ~2.2 mm).

---

## 1. Danh Sách File & Thông Số Đã Kiểm Chứng

Toàn bộ chi tiết được xuất ra cả file **B-Rep STEP** hợp lệ 1 khối đặc (lý tưởng khi mở bằng Fusion 360 hoặc import thẳng file STEP vào OrcaSlicer/Bambu Studio) và file **STL nhị phân kín (watertight)** ở đúng tọa độ lắp hoàn chỉnh (`Z = 0.00 mm` là mặt tiếp xúc feet chuột):

| Chi tiết | File STEP | File STL | Thể tích | PLA+ (1.24 g/cm³) | ABS / PA12 (1.05 g/cm³) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Vỏ OP1 Hex (Siêu nhẹ — MJF `0.85 mm`)** | [`step/op1_hex_shell.step`](step/op1_hex_shell.step) | [`stl/op1_hex_shell.stl`](stl/op1_hex_shell.stl) | 9.86 cm³ | 12.23 g | 10.35 g |
| **Vỏ OP1 Hex (Nút hông — MJF `0.85 mm`)** | [`step/op1_hex_shell_sidebuttons.step`](step/op1_hex_shell_sidebuttons.step) | [`stl/op1_hex_shell_sidebuttons.stl`](stl/op1_hex_shell_sidebuttons.stl) | 10.47 cm³ | 12.98 g | 10.99 g |
| **Vỏ OP1 Hex (Siêu nhẹ — FDM `1.02 mm`)** | [`step/op1_hex_shell_fdm.step`](step/op1_hex_shell_fdm.step) | [`stl/op1_hex_shell_fdm.stl`](stl/op1_hex_shell_fdm.stl) | 9.88 cm³ | 12.25 g | 10.37 g |
| **Vỏ OP1 Hex (Nút hông — FDM `1.02 mm`)** | [`step/op1_hex_shell_sidebuttons_fdm.step`](step/op1_hex_shell_sidebuttons_fdm.step) | [`stl/op1_hex_shell_sidebuttons_fdm.stl`](stl/op1_hex_shell_sidebuttons_fdm.stl) | 10.49 cm³ | 13.00 g | 11.01 g |
| **Khung đáy (R1 Pro)** | [`step/op1_skeletal_base.step`](step/op1_skeletal_base.step) | [`stl/op1_skeletal_base.stl`](stl/op1_skeletal_base.stl) | 3.83 cm³ | 4.75 g | 4.02 g |
| **Ngàm Lens PAW3395 (R1 Pro)** | [`step/paw3395_lens_holder.step`](step/paw3395_lens_holder.step) | [`stl/paw3395_lens_holder.stl`](stl/paw3395_lens_holder.stl) | 1.12 cm³ | 1.39 g | 1.18 g |
| **Khung đáy (R1 SE)** | [`step/op1_skeletal_base_r1se.step`](step/op1_skeletal_base_r1se.step) | [`stl/op1_skeletal_base_r1se.stl`](stl/op1_skeletal_base_r1se.stl) | 3.83 cm³ | 4.74 g | 4.02 g |
| **Ngàm Lens PAW3395SE (R1 SE)** | [`step/paw3395se_lens_holder.step`](step/paw3395se_lens_holder.step) | [`stl/paw3395se_lens_holder.stl`](stl/paw3395se_lens_holder.stl) | 1.27 cm³ | 1.57 g | 1.33 g |
| **Tổng bộ R1 Pro (Siêu nhẹ)** | — | — | **14.82 cm³** | **18.37 g** | **15.56 g** |
| **Tổng bộ R1 Pro (Có nút hông)** | — | — | **15.42 cm³** | **19.12 g** | **16.19 g** |
| **Tổng bộ R1 SE (Siêu nhẹ)** | — | — | **14.96 cm³** | **18.55 g** | **15.70 g** |
| **Tổng bộ R1 SE (Có nút hông)** | — | — | **15.56 cm³** | **19.30 g** | **16.34 g** |

- **File xem trước lắp ráp 3D:** [`stl/assembly_preview_with_pcb.glb`](stl/assembly_preview_with_pcb.glb) (R1 Pro siêu nhẹ), [`stl/assembly_preview_sidebuttons.glb`](stl/assembly_preview_sidebuttons.glb) (R1 Pro nút hông) và [`stl/assembly_preview_r1se_sidebuttons.glb`](stl/assembly_preview_r1se_sidebuttons.glb) (R1 SE nút hông).
- **Pin & Trọng lượng chuột hoàn chỉnh ước tính:**
  - **Pin zin R1 Pro Max `FPZ 502540` (500 mAh, `44 × 25 × 5 mm` tính cả BMS bọc Kapton, ~9.5 g):** **~38–42 g** hoàn chỉnh (đặt **xoay ngang**—cạnh dài 44 mm theo trục `X`, rộng 25 mm theo trục `Y`—ở giữa tại `X = -22.0..+22.0 mm`, `Y = +10.5..+35.5 mm`, `Z = 14.0..19.0 mm`, quay đầu Kapton vàng/dây nguồn sang phía `+X` cùng bên `Battery_Conn` và cố định bằng băng keo kapton/xốp; đã kiểm tra `0.000 mm³` va chạm với khoảng hở 0.5 mm + vùng uốn dây trên cả R1 Pro và R1 SE, đồng thời `0.000 mm³` với mô hình chữ T `DM119-KEY`).
  - **Pin LiPo nhẹ tùy chọn 150–250 mAh (~3–4 g):** **~31–35 g** hoàn chỉnh (gắn trên khung pin đáy sau `Y = +26..+40.5 mm`).
- **Tương thích con lăn (Scroll Wheel):** Đã kiểm tra va chạm `0.000 mm³` với cả con lăn zin 22 mm của VXE (`vxe-r1-pro-pcb.step`) lẫn con lăn siêu nhẹ `20 mm` (`scroll-20mm.obj`).

---

## 2. Khuyến Nghị Thông Số In MJF PA12 & FDM (0.4 mm)

- **MJF PA12 (Khuyến nghị hàng đầu):** Đặt in **HP Jet Fusion PA12 (bắn cát mịn, nhuộm đen)**. Không cần support; toàn bộ độ dày thành tối thiểu (`>= 0.79–0.85 mm`), bản lề dẻo (`0.85 mm`) và khe hở (`>= 0.90 mm`) đều đã được tối ưu cho PA12. Trước khi vặn vít, hãy dùng súng xịt khí nén thổi xuyên qua tất cả các lỗ ren M2 `D = 1.84 mm` và lỗ thoát bột `D = 1.20 mm` để đẩy sạch bột PA12 chưa thiêu kết tránh kẹt mũi ốc.

| Thông số | `op1_hex_shell` / `_sidebuttons` (`_fdm` cho FDM) | `op1_skeletal_base` / `_r1se` | `paw3395_lens_holder` / `paw3395se_` |
| :--- | :--- | :--- | :--- |
| **Chọn file vỏ** | **MJF PA12:** dùng bản thường (`0.85 mm` bản lề). **In FDM:** dùng bản **`*_fdm`** (`1.02 mm` bản lề bền lớp in hơn) | Dùng chung cho cả MJF và FDM | Dùng chung cho cả MJF và FDM |
| **Vật liệu** | **MJF PA12** (tốt nhất, nhuộm đen) / **PETG** (FDM) / PLA+ dẻo (vd. eSun PLA+) / ABS-ASA (máy có buồng kín) — *tránh PLA matte/silk, PA-CF/PETG-CF, resin SLA thường và TPU cho bản lề dẻo* | **MJF PA12** / PLA+ / PETG / PA-CF | **MJF PA12** (nhuộm đen) / **PETG / PLA+ đen đục** — bắt buộc đục/tối màu để chắn ánh sáng LED lọt |
| **Đầu phun / Độ cao lớp (FDM)** | 0.4 mm / **0.12–0.16 mm** | 0.4 mm / **0.16–0.20 mm** | 0.4 mm / **0.12–0.16 mm** |
| **Số tường / Độ đặc (FDM)** | **3 tường (walls)**, 100% infill | **3 tường (walls)**, 100% infill | **3 tường (walls)**, 100% infill |
| **Hướng đặt mẫu in (FDM)** | **Chúi đuôi xuống bàn (~40–45°)** hoặc đặt đứng (`Z`-up) bật **Tree Support chỉ trên bàn in (build plate only)**; ưu tiên đặt phần bản lề dẻo song song với mặt lớp in nếu có thể để tăng độ bền mỏi *(chặn support lọt vào khe tách nút LMB/RMB và khe chữ U cong `0.90 mm` bo đầu của nút hông MB4/MB5)* | **Đặt phẳng mặt đáy `Z = 0` xuống bàn** | **Đặt phẳng mặt đáy `Z = 0.25` xuống bàn** |
| **Có cần Support?** | MJF: **Không** / FDM: **Có** (Tree / Organic chỉ từ mặt bàn in) | **Không** (các cầu nối phẳng ngắn 10.6 mm dưới thanh kẹp sau tự bắt cầu sạch) | **Không** |

**Kiểm tra nhanh sau khi in xong:**
- Nhấp nhẹ từng nút LMB/RMB (và từng lẫy ngón cái MB4/MB5 trên bản `op1_hex_shell_sidebuttons`) 2–3 lần biên độ ~1 mm để thuần khớp bản lề dẻo `0.85 mm` — không bẻ ngược phím LMB/RMB lên trên trước khi lắp PCB.
- Làm sạch tơ nhựa hoặc bột nylon dư bên trong các lỗ ren tự cắt M2 (`D = 1.84 mm`) cùng các lỗ thoát bột PA12 (`D = 1.20 mm`) và vặn thử ốc zin trước khi lắp mạch (gồm cả 2 trụ trần `(-1.06, -10.60)` và `(+19.64, +18.49)` trên bản có nút hông).

---

## 3. Linh Kiện & Vật Tư Lắp Ráp (BOM)

- **7× ốc M2 zin của VXE R1 Pro** (bản siêu nhẹ) hoặc **9× ốc** (bản có nút hông), tận dụng lại từ chuột gốc:
  - **3×** ốc bắt PCB chính (1 trước-trái, 2 phía sau)
  - **4×** ốc bắt đáy–vỏ (nằm trong lỗ khoét chìm ở mặt dưới, tháo được mà không cần bóc feet)
  - **2×** ốc bắt mạch phụ nút hông trên trần vỏ *(chỉ dùng cho bản có nút hông)*
- **4–10× Feet PTFE dạng chấm (Dot Skates)** (khuyến nghị cỡ `6.0–6.5 mm`, dày `0.6–0.8 mm`) — các dải pad phẳng `Z = 0.00 mm` hỗ trợ dán **4 dot trước** (`(±7.0, -48.2)` & `(±17.5, -38.5)`), **4 dot sau** (`(±6.8, +47.8)` & `(±15.5, +44.0)`) cùng **2 pad tùy chọn trước/sau cảm biến** (`(0.0, -13.0/+23.0)` ở Pro hoặc `(0.0, -13.3/+23.8)` ở SE), tách hoàn toàn khỏi 4 lỗ ốc đáy.
- **Linh kiện từ VXE R1 Pro:** Mạch chính (Main PCB), thấu kính quang học PAW3395 (`Body59`), con lăn (22 mm zin hoặc `scroll-20mm`), pin, cùng **mạch phụ nút hông & cáp bẹ/JST VXE R1** *(chỉ dùng cho bản có nút hông)*.

---

## 4. Hướng Dẫn Lắp Ráp Từng Bước

1. **Đặt thấu kính PAW3395:** Thả thấu kính quang học trong suốt zin của PAW3395 vào hốc chữ nhật trên `paw3395_lens_holder` (đảm bảo phần lăng kính nằm ngay ngắn trên cửa sổ cảm biến ở giữa).
2. **Ghép trước Khung đáy + Ngàm Lens:** Đưa `paw3395_lens_holder` **từ dưới lên** xuyên qua ô cửa sổ trung tâm của `op1_skeletal_base` sao cho 2 trụ sau trượt vào 2 cổ dẫn hướng `D = 5.30 mm` và hai cánh kẹp bên nằm áp dưới hai thanh cầu giữ của khung đáy.
3. **Đặt PCB VXE R1:** Hạ mạch chính lên 3 trụ đỡ `Z = 6.20 mm` (1 trụ trước-trái trên khung đáy + 2 trụ sau trên ngàm lens), đồng thời đưa trục con lăn bên `-X` lọt vào chạc chữ U dẫn hướng `3.50 mm` trên khung đáy (`X = -5.90..-4.70`) và kiểm tra phần cạnh switch chuột nằm khít trên hai thanh ray đỡ dưới switch.
4. **Siết khóa cụm kẹp PCB:** Vặn **3 ốc PCB zin** từ mặt trên mạch xuống trụ trước-trái và 2 trụ sau của ngàm lens. Khi siết 2 ốc sau, cả cụm PCB – thấu kính PAW3395 – ngàm lens – khung đáy sẽ được ép chặt thành một khối cứng vững.
5. **Gắn pin:**
   - **Pin zin `FPZ 502540` (500 mAh, `44 × 25 × 5 mm` tính cả BMS):** Đặt **xoay ngang** (44 mm theo `X`, 25 mm theo `Y`) tại `X = -22.0..+22.0 mm`, `Y = +10.5..+35.5 mm`, `Z = 14.0..19.0 mm` với đầu Kapton vàng/dây nguồn quay sang phía `+X` (cùng bên `Battery_Conn`), cố định bằng băng keo kapton hoặc băng keo xốp vắt sang thành vỏ/khung đáy sau, đi dây gọn áp sát để không cấn qua lỗ lục giác ở lưng chuột.
   - **Pin LiPo nhẹ (150–250 mAh):** Cố định lên khung pin đáy sau (`Y = +26..+40.5 mm`) bằng băng dính 2 mặt hoặc dây rút/băng keo kapton mảnh qua các khe bên.
6. **Lắp mạch phụ nút hông *(Chỉ dành cho bản có nút hông)*:** Áp mạch phụ `DM119-KEY` vào mặt dưới của 2 trụ trần `Z = 23.50 mm` bên trong `op1_hex_shell_sidebuttons` sao cho hai switch góc vuông hướng về phía `+X`, vặn chặt bằng **2 ốc mạch phụ zin**, kiểm tra trụ nhấn trong `X = 24.30 mm` chạm chuẩn vào đầu nút MB4/MB5, rồi cắm cáp FPC/JST từ cổng `CON2` (`(+8.86, -3.21, 21.5)`) vào cổng `Side_Conn` trên PCB chính (`X = [-19.70, -11.10], Y_pcb = [2.37, 4.37]`; khoảng cách cáp `28.7 mm` đường thẳng / `45.7 mm` theo trục).
7. **Úp vỏ OP1 Hex:** Hạ thẳng vỏ trên xuống qua đầu cổng USB-C phía trước và con lăn sao cho 4 trụ ốc của vỏ tụt lọt vào **4 cốc định vị tự căn tâm** (`ID = 5.14 mm`, thành `0.88 mm`, cao `Z = 3.30 mm`) và mép đáy vỏ ôm khít gờ định vị thụt vào `0.40 mm` (khe hở mép `0.20 mm` trên mặt đáy `BASE_RIM_TOP_Z = 1.00 mm`).
8. **Bắt ốc vỏ & dán feet:** Vặn **4 ốc giữ vỏ** vào các lỗ chìm dưới đáy `op1_skeletal_base`, kiểm tra độ nảy dứt khoát của LMB/RMB (`0.15 mm` pre-travel — có thể mài nhẹ mặt pad nếu bị cấn hoặc dán thêm một lớp băng keo nhôm/kapton mỏng để chêm nếu muốn giảm hành trình) và MB4/MB5, rồi dán **4+4 feet PTFE chấm trước/sau (cùng 2 chấm gần sensor nếu muốn)** lên các vùng pad phẳng.

---

## 5. Kiểm tra LOD

Trước khi dán feet cố định, hãy đo khoảng cách từ mặt bàn di chuột đến mặt dưới PCB chính trên chuột **VXE R1 Pro / Pro Max zin** (khi đã có feet zin) và so sánh với thông số `DZ_PCB = 6.20 mm` cộng độ dày feet chấm (`0.6–0.8 mm` → tổng `~6.8–7.0 mm`). Nếu LOD bị cao hoặc mất tracking, hãy điều chỉnh độ dày feet hoặc biến `DZ_PCB` trong `cad/build_mod.py`.

---

## 6. Tái Tạo Hoặc Tùy Biến Thiết Kế (`cad/`)

Toàn bộ mô hình được dựng bằng code tham số mở. Hãy đặt các file STEP/OBJ nguồn (PCB R1 Pro, R1 SE, vỏ OP1 8k, `scroll-20mm.obj`) vào một thư mục và đặt biến môi trường `VXE_SRC_DIR` trỏ đến thư mục đó trước khi chạy:
- [`cad/inspect_brep.py`](cad/inspect_brep.py) — Phân tích hình học STEP gốc và biên dạng thành vỏ.
- [`cad/build_mod.py`](cad/build_mod.py) — Trình tạo tham số `build123d` / OpenCascade + `shapely` (`DZ_OP1`, `DY_PCB`, `DZ_PCB`, bước lưới lục giác, kích thước lỗ, tọa độ ốc/feet).
- [`cad/verify_and_render.py`](cad/verify_and_render.py) — Bộ kiểm tra tự động độ kín STL, kiểm tra giao cắt `manifold3d` `0.000 mm³` với cả 12 thành phần PCB, khối pin `502540` xoay ngang `44 × 25 × 5 mm` (gồm đầu dây) và mô hình chữ T `DM119-KEY` + `CON2` (theo ảnh FCC), kiểm tra kích thước chức năng và xuất ảnh kiểm chứng (`renders/`).
