# Bộ Mod Vỏ Lục Giác Siêu Nhẹ OP1 8k cho VXE R1 Pro & R1 SE

Đã thiết kế và kiểm chứng hoàn chỉnh bộ kit chuyển đổi dạng mô-đun có thể in 3D để đưa ruột **VXE R1 Pro** và **VXE R1 SE** sang form dáng **Endgame Gear OP1 8k** (`118.6 × 60.5 × 37.3 mm`, khoét lỗ lục giác bo góc, khung đáy xương hở và ngàm giữ thấu kính kẹp từ dưới lên), với **2 tùy chọn vỏ trên lắp thay thế trực tiếp cho nhau** cùng bộ khung đáy/ngàm lens riêng theo từng dòng mạch:
- **Vỏ Siêu Nhẹ (`op1_hex_shell`)** — lược bỏ nút hông (`12.23 g` PLA+ / `10.35 g` PA12).
- **Vỏ Có Nút Hông (`op1_hex_shell_sidebuttons`)** — tích hợp trụ bắt mạch phụ nút hông VXE R1 và **lẫy bấm ngón cái MB4/MB5 bản lề đối xứng, bo tròn 3D uốn theo vòm cong OP1** (`12.98 g` PLA+ / `10.99 g` PA12).

---

## Tổng Quan Bộ Kit & Ảnh Render Kiểm Chứng

![Tổng quan bộ 3 chi tiết gồm vỏ OP1 lục giác, khung đáy xương hở và ngàm giữ thấu kính PAW3395](renders/overview_3part_kit.png)

| Chi tiết | STEP (B-Rep) | STL (Nhị phân kín) | Thể tích | PLA+ (1.24 g/cm³) | ABS/PA12 (1.05 g/cm³) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Vỏ OP1 Hex (Siêu nhẹ)** | [`op1_hex_shell.step`](step/op1_hex_shell.step) | [`op1_hex_shell.stl`](stl/op1_hex_shell.stl) | 9.86 cm³ | 12.23 g | 10.35 g |
| **Vỏ OP1 Hex (Có nút hông)** | [`op1_hex_shell_sidebuttons.step`](step/op1_hex_shell_sidebuttons.step) | [`op1_hex_shell_sidebuttons.stl`](stl/op1_hex_shell_sidebuttons.stl) | 10.47 cm³ | 12.98 g | 10.99 g |
| **Khung đáy (R1 Pro)** | [`op1_skeletal_base.step`](step/op1_skeletal_base.step) | [`op1_skeletal_base.stl`](stl/op1_skeletal_base.stl) | 3.83 cm³ | 4.75 g | 4.02 g |
| **Ngàm Lens PAW3395 (R1 Pro)** | [`paw3395_lens_holder.step`](step/paw3395_lens_holder.step) | [`paw3395_lens_holder.stl`](stl/paw3395_lens_holder.stl) | 1.12 cm³ | 1.39 g | 1.18 g |
| **Khung đáy (R1 SE)** | [`op1_skeletal_base_r1se.step`](step/op1_skeletal_base_r1se.step) | [`op1_skeletal_base_r1se.stl`](stl/op1_skeletal_base_r1se.stl) | 3.83 cm³ | 4.74 g | 4.02 g |
| **Ngàm Lens PAW3395SE (R1 SE)** | [`paw3395se_lens_holder.step`](step/paw3395se_lens_holder.step) | [`paw3395se_lens_holder.stl`](stl/paw3395se_lens_holder.stl) | 1.27 cm³ | 1.57 g | 1.33 g |
| **Tổng bộ R1 Pro (Siêu nhẹ)** | — | [`assembly_preview_with_pcb.glb`](stl/assembly_preview_with_pcb.glb) | **14.82 cm³** | **18.37 g** | **15.56 g** |
| **Tổng bộ R1 Pro (Có nút hông)** | — | [`assembly_preview_sidebuttons.glb`](stl/assembly_preview_sidebuttons.glb) | **15.42 cm³** | **19.12 g** | **16.19 g** |
| **Tổng bộ R1 SE (Siêu nhẹ)** | — | — | **14.96 cm³** | **18.55 g** | **15.70 g** |
| **Tổng bộ R1 SE (Có nút hông)** | — | [`assembly_preview_r1se_sidebuttons.glb`](stl/assembly_preview_r1se_sidebuttons.glb) | **15.56 cm³** | **19.30 g** | **16.34 g** |

---

## Phiên Bản Có Nút Hông Lẫy Ngón Cái (`op1_hex_shell_sidebuttons`)

![Ảnh kiểm chứng vỏ có nút hông với lẫy MB4/MB5 bo tròn 3D uốn theo vòm cong OP1, mặt cắt ngang bản lề và trụ bắt PCB phụ ở Z=23.50 mm](renders/sidebuttons_variant_check.png)

- **Trụ bắt mạch phụ nút hông gia cố dày:** Hai trụ ốc trần vỏ (`OD = 5.50 mm`, lỗ tự taro M2 `ID = 1.84 mm` kèm lỗ thoát bột PA12 `D = 1.20 mm`) tại **`(-1.060, -10.600)`** (trước, neo sống lưng `3.6 × 6.2 mm` + gân ngang trần `7.4 × 2.8 mm`) và **`(+19.640, +18.490)`** (sau, neo khối vai `5.2 × 3.8 × 5.6 mm` vào vách vai phải dưới vùng lưới lục giác) với mặt tựa phẳng đúng **`Z = 23.500 mm`**.
- **Gia cố 4 trụ ốc vỏ–đáy chống gãy khi bóc support:** Giữ nguyên đoạn chân định vị dưới `OD = 4.70 mm` (`Z = 2.00..3.55 mm`) để lọt vừa 4 cốc base, phần thân trên từ `Z = 3.55 mm` tăng dày lên **`OD = 5.90 mm`** (trước) / **`OD = 6.20 mm`** (sau) kèm gân neo 2 tầng bám rộng (`5.6 / 7.2 mm`) vào thành vỏ.
- **Lẫy bấm ngón cái MB4/MB5 uốn cong theo vòm OP1 (`+X` Thumb Wall):**
  - Mặt bấm **bo tròn 3D dạng vòm elip mượt** (độ nhô đỉnh `+1.05 mm`) chạy dọc theo đúng đường cong parabol nút hông của OP1 8k (`z_arch(y) = 23.15 - 0.0068 × (y - 4.0)²` đo từ `OP1_Shell_NEW.stp`), ôm sát độ nghiêng thành vỏ `+X` và không có cạnh sắc gồ ghề.
  - **MB5 (Nút trước):** Bản lề dẻo ở `Y = -21.20 mm`, đầu trụ nhấn trong chạm chính xác tọa độ `(+24.300, -16.000, +20.500) mm` (`Y = [-17.90..-14.10], Z = [19.10..21.90]`).
  - **MB4 (Nút sau):** Bản lề dẻo ở `Y = +7.70 mm` (cổ bản lề ~3.8 mm cân bằng độ nảy với MB5), đầu trụ nhấn dạng chữ L bước bậc nối từ lẫy vòm cao xuống đúng vị trí switch `(+24.300, +0.900, +20.700) mm` (`Y = [-2.10..+3.90], Z = [19.10..22.30]`).
  - Khoét khe chữ U `0.90 mm` uốn theo `z_arch(y) ± 2.65 mm` với hai đầu gốc bản lề bo tròn giảm ứng suất (`R = 0.45 mm`) và khe chia giữa `1.20 mm` vuông góc với đường vòm tại `Y = -8.00 mm`.
  - Dùng chung hoàn toàn `op1_skeletal_base`, `paw3395_lens_holder` và cụm nhấn LMB/RMB `Z = 14.150 mm` (chỉ nặng hơn bản siêu nhẹ `+0.75 g` PLA+ / `+0.64 g` PA12).

---

## Phiên Bản Đáy & Ngàm Lens Riêng Cho VXE R1 SE (`op1_skeletal_base_r1se` & `paw3395se_lens_holder`)

![Kiểm chứng khung đáy VXE R1 SE, ngàm PAW3395SE lens holder, độ khớp 12 khối PCB R1 SE và mặt cắt ngang/dọc](renders/r1se_fitment_check.png)

- **Thiết kế khớp chuẩn mạch VXE R1 SE:** Giữ nguyên trụ ốc trước (`(+8.426, -17.167)`) và tương thích hoàn toàn với cả 2 vỏ trên (`0.0000 mm³` va chạm trên cả 12 khối PCB R1 SE), đồng thời dời 2 trụ ốc sau lùi `+2.000 mm` về **`(+15.268, +14.108)`** và **`(-15.732, +14.108)`** (`Z = 6.200 mm`), lùi khung pin ra sau (`Y = +24.0..+42.0 mm`) để nhường đuôi PCB R1 SE dài hơn (`Y = +28.67 mm`), và tạo `paw3395se_lens_holder` (`16.80 × 23.20 mm`, mặt đáy hốc `Z = 3.150 mm` cho đáy lens `Z = 3.200 mm`, cửa sổ quang học thông suốt `10.4 × 19.6 mm` tại `(0.000, +5.250)` không chắn lăng kính IR 45°).
- **Cập nhật ngàm lens R1 Pro theo mạch thực tế (`paw3395_lens_holder`):** Dạng chữ U mở vách trước (`22.80 × 24.20 mm`, lọt vừa khung đáy đã in `24.4 × 25.5 mm`), hốc rộng `20.40 mm` mở thoát phía trước trên mức `Z = 2.150 mm` và cửa sổ quang `10.4 × 16.0 mm` tại `(0.000, +4.200)` khớp hoàn toàn thấu kính thực tế (`Y ≈ -6.8..+13.8 mm`).

---

## Độ Khít Phần Cứng Bên Trong & Mặt Cắt CAD Thực

![Mô phỏng vỏ OP1 trong suốt cùng mạch VXE R1 Pro, switch, encoder, con lăn và thấu kính PAW3395](renders/internal_pcb_fitment.png)

![Kiểm tra mặt cắt CAD 2D thực tại trục giữa X=0, trục nhấn LMB X=+16.85 và cụm kẹp ốc sau Y=+12.11](renders/cross_sections_check.png)

### Điểm Nổi Bật Về Thiết Kế & Độ Khớp Lắp
- **Chuẩn tọa độ mạch VXE R1 Pro:** Sử dụng chính xác sơ đồ lỗ ốc của `vxe-r1-pro-pcb.step` (`(+8.43, -17.17)` cho trụ trước trên khung đáy; `(+15.27, +12.11)` và `(-15.73, +12.11)` cho 2 trụ sau tích hợp thẳng trên `paw3395_lens_holder`, tất cả phẳng tại `Z = 6.200 mm`).
- **Căn chỉnh 0 va chạm (`DY_PCB = +2.50 mm`, `DZ_PCB = +6.20 mm`, `DZ_OP1 = +0.80 mm`):** Giữ nguyên kích thước vỏ OP1 8k không scale (`37.27 mm` chiều cao) với khoảng hở B-Rep `1.054 mm` phía trên Rotary Encoder, hở `0.562 mm` ở mép PCB bên `-X`, khe con lăn kéo dài `X = [-4.15, +4.15], Y = [-46.0, -18.0]` tương thích cả con lăn zin 22 mm lẫn `scroll-20mm.obj`, cùng hốc cổng USB-C thông thoáng ở mũi chuột.
- **Tối ưu cơ khí FDM / MJF PA12 & tự căn tâm vỏ–đáy:** Bản lề dẻo trigger dày `0.85 mm` (tinh chỉnh cho MJF PA12) giấu gọn dưới rãnh tách vỏ, nới rộng khe mũi LMB–RMB lên `1.10 mm` và khe mép ngoài nút–thành vỏ lên `1.06 mm` để bấm không cạ, lỗ ren M2 `1.84 mm` kèm lỗ thoát bột `D = 1.20 mm` tối ưu cho MJF PA12, trụ nhấn switch chuột chính dừng ở `Z = 14.150 mm` (`0.15 mm` pre-travel trên đỉnh switch `14.000 mm`), hai thanh ray đỡ dưới switch có rãnh thoát chân hàn ở giữa, gia cố cầu kẹp sau rộng `7.40 mm` (thành `0.82–1.05 mm` quanh lỗ dẫn hướng `D = 5.30 mm`), tích hợp **chạc chữ U giữ trục con lăn `-X`** (`X = [-5.90..-4.70]`, `Y = -30.25`, khe `3.50 mm` vươn lên `Z = 18.800 mm` chừa khoảng nhấn nút giữa xuống `Z = 12.20 mm`), **4 cốc định vị tự căn tâm trụ ốc** (`ID = 5.14 mm`, thành `0.88 mm` đạt chuẩn MJF, `Z = 3.30 mm`, khe trượt `0.22 mm`) + gờ `inner_lip` (`Z = 2.28 mm`, thụt vào `0.40 mm` trên mặt đáy `BASE_RIM_TOP_Z = 1.00 mm`, khe hở mép `0.20 mm`) giúp úp vỏ là tự khóa đúng tâm ngay, 4 pad dán feet chấm ở 4 góc (`Z = 0.000 mm`), 4 lỗ ốc vỏ khoét chìm (`D = 4.60 mm`) nằm ngoài vùng feet, và hỗ trợ pin zin `FPZ 502540` (`44 × 25 × 5 mm` tính cả BMS bọc Kapton) xoay ngang ở `X = [-22.0, +22.0], Y = [10.5, 35.5], Z = [14.0, 19.0]` với đầu Kapton/dây quay sang phía `+X` cùng bên `Battery_Conn` (hoặc pin LiPo nhỏ 150–250 mAh trên khung đáy sau `Y = [26.0, 40.5]`).
- **Kết quả kiểm tra tự động ([`cad/verify_and_render.py`](cad/verify_and_render.py)):**
  - Cả 6 file `.step` đều hợp lệ (`1` khối solid mỗi file); cả 6 file `.stl` đều đạt `watertight=True` và `is_winding_consistent=True`.
  - Giao cắt boolean `manifold3d` của cả 4 tổ hợp bộ kit (R1 Pro & R1 SE × vỏ Siêu nhẹ & Có nút hông với khung đáy và ngàm lens tương ứng) = **`0.0000 mm³`**.
  - Giao cắt boolean đối chiếu với toàn bộ 12 khối solid trong `vxe-r1-pro-pcb.step`, toàn bộ 12 khối trong `vxe-r1-se-pcb.step`, `scroll-20mm.obj`, khối pin `502540` xoay ngang `44 × 25 × 5 mm` (`+0.5 mm` margin + vùng uốn dây) và mô hình chữ T `DM119-KEY` + `CON2` (khoảng cách cáp `CON2` → `Side_Conn`: `28.7 mm` đường thẳng / `45.7 mm` theo trục) = **`0.0000 mm³`**.
  - Kích thước chức năng đạt chuẩn: đầu nhấn LMB/RMB `Z = 14.150 mm`, mặt tựa mạch phụ nút hông `Z = 23.500 mm`, đầu nhấn MB4/MB5 `X = 24.300 mm`, trụ PCB chính `Z = 6.200 mm` (`Y = +12.11` Pro / `Y = +14.11` SE), cửa sổ quang học & đường dây USB-C = **`0.0000 mm³`** cản trở.

Thông số in chi tiết và hướng dẫn lắp ráp 7 ốc (bản siêu nhẹ) / 9 ốc (bản có nút hông) xem tại [`README_vi.md`](README_vi.md).
