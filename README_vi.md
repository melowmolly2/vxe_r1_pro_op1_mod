# Mod Vỏ Siêu Nhẹ OP1 8k Lục Giác cho VXE R1 Pro (Bộ 3 Chi Tiết + Phiên Bản Có Nút Hông)

Bộ kit in 3D tối ưu trọng lượng gồm vỏ trên, khung đáy xương hở (skeletal base) và ngàm giữ thấu kính cảm biến PAW3395 kẹp từ dưới lên, giúp chuyển đổi mạch **VXE R1 Pro** sang dáng chuột **Endgame Gear OP1 8k** (`118.6 × 60.5 × 37.3 mm`, khoét lỗ lục giác bo góc giảm trọng lượng). Bộ kit có **2 tùy chọn vỏ trên dùng chung một khung đáy và ngàm lens**:
- **`op1_hex_shell`** — Phiên bản siêu nhẹ tối giản (lược bỏ nút hông).
- **`op1_hex_shell_sidebuttons`** — Phiên bản có sẵn trụ bắt mạch phụ nút hông VXE R1 (`Z = 23.50 mm`) cùng **hai lẫy bấm ngón cái MB4/MB5 bản lề đối xứng, uốn cong theo vòm thân OP1**.

> **Lưu ý phân biệt R1 Pro và R1S:** Trụ ốc mạch chính phía trước trong bộ kit này sử dụng đúng tọa độ PCB của **VXE R1 Pro** (`+8.43, -17.17` trong hệ tọa độ lắp ráp), đã đối chiếu trực tiếp từ `vxe-r1-pro-pcb.step`, **không** dùng chung được với bản mod của VXE R1S (do lỗ ốc trước của R1S nằm lệch về phía trước ~2.2 mm).

---

## 1. Danh Sách File & Thông Số Đã Kiểm Chứng

Toàn bộ chi tiết được xuất ra cả file **B-Rep STEP** hợp lệ 1 khối đặc (lý tưởng khi mở bằng Fusion 360 hoặc import thẳng file STEP vào OrcaSlicer/Bambu Studio) và file **STL nhị phân kín (watertight)** ở đúng tọa độ lắp hoàn chỉnh (`Z = 0.00 mm` là mặt tiếp xúc feet chuột):

| Chi tiết | File STEP | File STL | Thể tích | PLA+ (1.24 g/cm³) | ABS / PA12 (1.05 g/cm³) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Vỏ OP1 Hex (Siêu nhẹ)** | [`step/op1_hex_shell.step`](step/op1_hex_shell.step) | [`stl/op1_hex_shell.stl`](stl/op1_hex_shell.stl) | 9.32 cm³ | 11.56 g | 9.79 g |
| **Vỏ OP1 Hex (Có nút hông)** | [`step/op1_hex_shell_sidebuttons.step`](step/op1_hex_shell_sidebuttons.step) | [`stl/op1_hex_shell_sidebuttons.stl`](stl/op1_hex_shell_sidebuttons.stl) | 9.69 cm³ | 12.01 g | 10.17 g |
| **Khung đáy xương hở** | [`step/op1_skeletal_base.step`](step/op1_skeletal_base.step) | [`stl/op1_skeletal_base.stl`](stl/op1_skeletal_base.stl) | 3.04 cm³ | 3.77 g | 3.19 g |
| **Ngàm giữ Lens PAW3395** | [`step/paw3395_lens_holder.step`](step/paw3395_lens_holder.step) | [`stl/paw3395_lens_holder.stl`](stl/paw3395_lens_holder.stl) | 1.11 cm³ | 1.38 g | 1.17 g |
| **Tổng bộ in (Siêu nhẹ)** | — | — | **13.48 cm³** | **16.71 g** | **14.15 g** |
| **Tổng bộ in (Có nút hông)** | — | — | **13.84 cm³** | **17.17 g** | **14.54 g** |

- **File xem trước lắp ráp 3D:** [`stl/assembly_preview_with_pcb.glb`](stl/assembly_preview_with_pcb.glb) (bản siêu nhẹ) và [`stl/assembly_preview_sidebuttons.glb`](stl/assembly_preview_sidebuttons.glb) (bản có nút hông).
- **Trọng lượng chuột hoàn chỉnh ước tính** (gồm mạch VXE R1 Pro zin + switch + con lăn + pin LiPo 150–250 mAh + 4 feet chấm): **~31–35 g**.
- **Tương thích con lăn (Scroll Wheel):** Đã kiểm tra va chạm `0.000 mm³` với cả con lăn zin 22 mm của VXE (`vxe-r1-pro-pcb.step`) lẫn con lăn siêu nhẹ `20 mm` (`scroll-20mm.obj`).

---

## 2. Khuyến Nghị Thông Số In FDM (Đầu Phun 0.4 mm)

| Thông số | `op1_hex_shell` / `op1_hex_shell_sidebuttons` | `op1_skeletal_base` | `paw3395_lens_holder` |
| :--- | :--- | :--- | :--- |
| **Vật liệu** | PLA+ / PETG / ABS / PA-CF *(tránh dùng PLA lì/matte giòn cho phần bản lề dẻo living hinge)* | PLA+ / ABS / PA-CF | PLA+ / PETG / ABS *(ưu tiên màu tối/đục để chắn ánh sáng LED lọt)* |
| **Đầu phun / Độ cao lớp** | 0.4 mm / **0.12–0.16 mm** | 0.4 mm / **0.16–0.20 mm** | 0.4 mm / **0.12–0.16 mm** |
| **Số tường / Độ đặc (Infill)** | **3 tường (walls)**, 100% infill | **3 tường (walls)**, 100% infill | **3 tường (walls)**, 100% infill |
| **Hướng đặt mẫu in** | **Chúi đuôi xuống bàn (~40–45°)** hoặc đặt đứng (`Z`-up) bật **Tree Support chỉ trên bàn in (build plate only)** *(chặn support lọt vào khe tách nút LMB/RMB và khe chữ U cong `0.60 mm` bo đầu của nút hông MB4/MB5)* | **Đặt phẳng mặt đáy `Z = 0` xuống bàn** | **Đặt phẳng mặt đáy `Z = 0.25` xuống bàn** |
| **Có cần Support?** | Có (Tree / Organic chỉ từ mặt bàn in) | **Không** (các cầu nối phẳng ngắn 10.6 mm dưới thanh kẹp sau tự bắt cầu sạch) | **Không** |

**Kiểm tra nhanh sau khi in xong:**
- Nhấp nhẹ từng nút LMB/RMB (và từng lẫy ngón cái MB4/MB5 trên bản `op1_hex_shell_sidebuttons`) 2–3 lần biên độ ~1 mm để thuần khớp bản lề dẻo.
- Làm sạch tơ nhựa bên trong các lỗ ren tự cắt M2 (`D = 1.88 mm`) và vặn thử ốc zin trước khi lắp mạch (gồm cả 2 trụ trần `(-1.06, -10.60)` và `(+19.64, +18.49)` trên bản có nút hông).

---

## 3. Linh Kiện & Vật Tư Lắp Ráp (BOM)

- **7× ốc M2 zin của VXE R1 Pro** (bản siêu nhẹ) hoặc **9× ốc** (bản có nút hông), tận dụng lại từ chuột gốc:
  - **3×** ốc bắt PCB chính (1 trước-trái, 2 phía sau)
  - **4×** ốc bắt đáy–vỏ (nằm trong lỗ khoét chìm ở mặt dưới, tháo được mà không cần bóc feet)
  - **2×** ốc bắt mạch phụ nút hông trên trần vỏ *(chỉ dùng cho bản có nút hông)*
- **4× Feet PTFE dạng chấm (Dot Skates)** đường kính tối đa **8.5 mm**, dán vào 4 pad góc rộng tại `X = ±16.5, Y = -40.0` và `X = ±15.5, Y = +44.0`.
- **Linh kiện từ VXE R1 Pro:** Mạch chính (Main PCB), thấu kính quang học PAW3395 (`Body59`), con lăn (22 mm zin hoặc `scroll-20mm`), pin, cùng **mạch phụ nút hông & cáp bẹ/JST VXE R1** *(chỉ dùng cho bản có nút hông)*.

---

## 4. Hướng Dẫn Lắp Ráp Từng Bước

1. **Đặt thấu kính PAW3395:** Thả thấu kính quang học trong suốt zin của PAW3395 vào hốc chữ nhật trên `paw3395_lens_holder` (đảm bảo phần lăng kính nằm ngay ngắn trên cửa sổ cảm biến ở giữa).
2. **Ghép trước Khung đáy + Ngàm Lens:** Đưa `paw3395_lens_holder` **từ dưới lên** xuyên qua ô cửa sổ trung tâm của `op1_skeletal_base` sao cho 2 trụ sau trượt vào 2 cổ dẫn hướng `D = 5.30 mm` và hai cánh kẹp bên nằm áp dưới hai thanh cầu giữ của khung đáy.
3. **Đặt PCB VXE R1 Pro:** Hạ mạch chính lên 3 trụ đỡ `Z = 6.20 mm` (1 trụ trước-trái trên khung đáy + 2 trụ sau trên ngàm lens), kiểm tra phần cạnh switch chuột nằm khít trên hai thanh ray đỡ dưới switch.
4. **Siết khóa cụm kẹp PCB:** Vặn **3 ốc PCB zin** từ mặt trên mạch xuống trụ trước-trái và 2 trụ sau của ngàm lens. Khi siết 2 ốc sau, cả cụm PCB – thấu kính PAW3395 – ngàm lens – khung đáy sẽ được ép chặt thành một khối cứng vững.
5. **Gắn pin:** Cố định pin LiPo lên khung pin có rãnh luồn dây ở phía sau (`Y = +22..+40 mm`) bằng băng dính 2 mặt hoặc dây rút/băng keo kapton mảnh qua các khe bên, sau đó cắm giắc JST pin (đi dây gọn áp sát để không cấn qua lỗ lục giác ở lưng chuột).
6. **Lắp mạch phụ nút hông *(Chỉ dành cho bản có nút hông)*:** Áp mạch phụ VXE R1 vào mặt dưới của 2 trụ trần `Z = 23.50 mm` bên trong `op1_hex_shell_sidebuttons` sao cho hai switch góc vuông hướng về phía `+X`, vặn chặt bằng **2 ốc mạch phụ zin**, kiểm tra trụ nhấn trong `X = 24.30 mm` chạm chuẩn vào đầu nút MB4/MB5, rồi cắm cáp mạch phụ vào cổng `Side_Conn` trên PCB chính (`X = [-19.70, -11.10], Y_pcb = [2.37, 4.37]`).
7. **Úp vỏ OP1 Hex:** Hạ thẳng vỏ trên xuống qua đầu cổng USB-C phía trước và con lăn sao cho mép đáy vỏ lọt khít vào gờ định vị bên trong của khung đáy.
8. **Bắt ốc vỏ & dán feet:** Vặn **4 ốc giữ vỏ** vào các lỗ chìm dưới đáy `op1_skeletal_base`, kiểm tra độ nảy dứt khoát của LMB/RMB (`0.08 mm` pre-travel) và MB4/MB5, rồi dán **4 feet PTFE chấm** vào 4 pad góc.

---

## 5. Tái Tạo Hoặc Tùy Biến Thiết Kế (`cad/`)

Toàn bộ mô hình được dựng bằng code tham số mở:
- [`cad/inspect_brep.py`](cad/inspect_brep.py) — Phân tích hình học STEP gốc và biên dạng thành vỏ.
- [`cad/build_mod.py`](cad/build_mod.py) — Trình tạo tham số `build123d` / OpenCascade + `shapely` (`DZ_OP1`, `DY_PCB`, `DZ_PCB`, bước lưới lục giác, kích thước lỗ, tọa độ ốc/feet).
- [`cad/verify_and_render.py`](cad/verify_and_render.py) — Bộ kiểm tra tự động độ kín STL, kiểm tra giao cắt `manifold3d` `0.000 mm³` với cả 12 thành phần PCB, kiểm tra kích thước chức năng và xuất ảnh kiểm chứng (`renders/`).
