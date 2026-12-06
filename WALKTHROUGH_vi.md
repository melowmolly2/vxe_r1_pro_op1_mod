# Bộ Mod Vỏ Lục Giác Siêu Nhẹ OP1 8k cho VXE R1 Pro

Đã thiết kế và kiểm chứng hoàn chỉnh bộ kit chuyển đổi dạng mô-đun có thể in 3D để đưa ruột **VXE R1 Pro** sang form dáng **Endgame Gear OP1 8k** (`118.6 × 60.5 × 37.3 mm`, khoét lỗ lục giác bo góc, khung đáy xương hở và ngàm giữ thấu kính PAW3395 kẹp từ dưới lên), với **2 tùy chọn vỏ trên lắp thay thế trực tiếp cho nhau**:
- **Vỏ Siêu Nhẹ (`op1_hex_shell`)** — lược bỏ nút hông (`11.56 g` PLA+).
- **Vỏ Có Nút Hông (`op1_hex_shell_sidebuttons`)** — tích hợp trụ bắt mạch phụ nút hông VXE R1 và **lẫy bấm ngón cái MB4/MB5 bản lề đối xứng, bo tròn 3D uốn theo vòm cong OP1** (`12.01 g` PLA+).

---

## Tổng Quan Bộ Kit & Ảnh Render Kiểm Chứng

![Tổng quan bộ 3 chi tiết gồm vỏ OP1 lục giác, khung đáy xương hở và ngàm giữ thấu kính PAW3395](renders/overview_3part_kit.png)

| Chi tiết | STEP (B-Rep) | STL (Nhị phân kín) | Thể tích | PLA+ (1.24 g/cm³) | ABS/PA12 (1.05 g/cm³) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Vỏ OP1 Hex (Siêu nhẹ)** | [`op1_hex_shell.step`](step/op1_hex_shell.step) | [`op1_hex_shell.stl`](stl/op1_hex_shell.stl) | 9.32 cm³ | 11.56 g | 9.79 g |
| **Vỏ OP1 Hex (Có nút hông)** | [`op1_hex_shell_sidebuttons.step`](step/op1_hex_shell_sidebuttons.step) | [`op1_hex_shell_sidebuttons.stl`](stl/op1_hex_shell_sidebuttons.stl) | 9.69 cm³ | 12.01 g | 10.17 g |
| **Khung đáy xương hở** | [`op1_skeletal_base.step`](step/op1_skeletal_base.step) | [`op1_skeletal_base.stl`](stl/op1_skeletal_base.stl) | 3.04 cm³ | 3.77 g | 3.19 g |
| **Ngàm giữ Lens PAW3395** | [`paw3395_lens_holder.step`](step/paw3395_lens_holder.step) | [`paw3395_lens_holder.stl`](stl/paw3395_lens_holder.stl) | 1.11 cm³ | 1.38 g | 1.17 g |
| **Tổng bộ (Siêu nhẹ)** | — | [`assembly_preview_with_pcb.glb`](stl/assembly_preview_with_pcb.glb) | **13.48 cm³** | **16.71 g** | **14.15 g** |
| **Tổng bộ (Có nút hông)** | — | [`assembly_preview_sidebuttons.glb`](stl/assembly_preview_sidebuttons.glb) | **13.84 cm³** | **17.17 g** | **14.54 g** |

---

## Phiên Bản Có Nút Hông Lẫy Ngón Cái (`op1_hex_shell_sidebuttons`)

![Ảnh kiểm chứng vỏ có nút hông với lẫy MB4/MB5 bo tròn 3D uốn theo vòm cong OP1, mặt cắt ngang bản lề và trụ bắt PCB phụ ở Z=23.50 mm](renders/sidebuttons_variant_check.png)

- **Trụ bắt mạch phụ nút hông:** Hai trụ ốc trần vỏ (`OD = 4.20 mm`, lỗ tự taro M2 `ID = 1.88 mm`) tại **`(-1.060, -10.600)`** (trước) và **`(+19.640, +18.490)`** (sau, nối giằng ngang vào vách vai phải dưới vùng lưới lục giác) với mặt tựa phẳng đúng **`Z = 23.500 mm`**.
- **Lẫy bấm ngón cái MB4/MB5 uốn cong theo vòm OP1 (`+X` Thumb Wall):**
  - Mặt bấm **bo tròn 3D dạng vòm elip mượt** (độ nhô đỉnh `+1.05 mm`) chạy dọc theo đúng đường cong parabol nút hông của OP1 8k (`z_arch(y) = 23.15 - 0.0068 × (y - 4.0)²` đo từ `OP1_Shell_NEW.stp`), ôm sát độ nghiêng thành vỏ `+X` và không có cạnh sắc gồ ghề.
  - **MB5 (Nút trước):** Bản lề dẻo ở `Y = -21.20 mm`, đầu trụ nhấn trong chạm chính xác tọa độ `(+24.300, -16.000, +20.500) mm` (`Y = [-17.90..-14.10], Z = [19.10..21.90]`).
  - **MB4 (Nút sau):** Bản lề dẻo ở `Y = +7.70 mm` (cổ bản lề ~3.8 mm cân bằng độ nảy với MB5), đầu trụ nhấn dạng chữ L bước bậc nối từ lẫy vòm cao xuống đúng vị trí switch `(+24.300, +0.900, +20.700) mm` (`Y = [-2.10..+3.90], Z = [19.10..22.30]`).
  - Khoét khe chữ U `0.60 mm` uốn theo `z_arch(y) ± 2.50 mm` với hai đầu gốc bản lề bo tròn giảm ứng suất (`R = 0.30 mm`) và khe chia giữa `0.85 mm` vuông góc với đường vòm tại `Y = -8.00 mm`.
  - Dùng chung hoàn toàn `op1_skeletal_base`, `paw3395_lens_holder` và cụm nhấn LMB/RMB `Z = 14.080 mm` (chỉ nặng hơn bản siêu nhẹ `+0.45 g`).

---

## Độ Khít Phần Cứng Bên Trong & Mặt Cắt CAD Thực

![Mô phỏng vỏ OP1 trong suốt cùng mạch VXE R1 Pro, switch, encoder, con lăn và thấu kính PAW3395](renders/internal_pcb_fitment.png)

![Kiểm tra mặt cắt CAD 2D thực tại trục giữa X=0, trục nhấn LMB X=+16.85 và cụm kẹp ốc sau Y=+12.11](renders/cross_sections_check.png)

### Điểm Nổi Bật Về Thiết Kế & Độ Khớp Lắp
- **Chuẩn tọa độ mạch VXE R1 Pro:** Sử dụng chính xác sơ đồ lỗ ốc của `vxe-r1-pro-pcb.step` (`(+8.43, -17.17)` cho trụ trước trên khung đáy; `(+15.27, +12.11)` và `(-15.73, +12.11)` cho 2 trụ sau tích hợp thẳng trên `paw3395_lens_holder`, tất cả phẳng tại `Z = 6.200 mm`).
- **Căn chỉnh 0 va chạm (`DY_PCB = +2.50 mm`, `DZ_PCB = +6.20 mm`, `DZ_OP1 = +0.80 mm`):** Giữ nguyên kích thước vỏ OP1 8k không scale (`37.27 mm` chiều cao) với khoảng hở B-Rep `1.054 mm` phía trên Rotary Encoder, hở `0.562 mm` ở mép PCB bên `-X`, khe con lăn kéo dài `X = [-4.15, +4.15], Y = [-46.0, -18.0]` tương thích cả con lăn zin 22 mm lẫn `scroll-20mm.obj`, cùng hốc cổng USB-C thông thoáng ở mũi chuột.
- **Tối ưu cơ khí cho in FDM 0.4 mm:** Bản lề dẻo trigger dày `0.95–1.10 mm` giấu gọn dưới rãnh tách vỏ, trụ nhấn switch chuột chính dừng ở `Z = 14.080 mm` (`0.08 mm` pre-travel trên đỉnh switch `14.000 mm`), hai thanh ray đỡ dưới switch có rãnh thoát chân hàn ở giữa, 4 pad dán feet chấm ở 4 góc (`Z = 0.000 mm`) và 4 lỗ ốc vỏ khoét chìm (`D = 4.60 mm`) nằm ngoài vùng feet.
- **Kết quả kiểm tra tự động ([`cad/verify_and_render.py`](cad/verify_and_render.py)):**
  - Cả 4 file `.step` đều hợp lệ (`1` khối solid mỗi file); cả 4 file `.stl` đều đạt `watertight=True` và `is_winding_consistent=True`.
  - Giao cắt boolean `manifold3d` giữa các chi tiết của cả 2 bộ kit (`op1_hex_shell` & `op1_hex_shell_sidebuttons` với khung đáy và ngàm lens) = **`0.0000 mm³`**.
  - Giao cắt boolean của cả 4 chi tiết in đối chiếu với toàn bộ 12 khối solid trong `vxe-r1-pro-pcb.step` + `scroll-20mm.obj` = **`0.0000 mm³`**.
  - Kích thước chức năng đạt chuẩn: đầu nhấn LMB/RMB `Z = 14.080 mm`, mặt tựa mạch phụ nút hông `Z = 23.500 mm`, đầu nhấn MB4/MB5 `X = 24.300 mm`, trụ PCB chính `Z = 6.200 mm`, cửa sổ quang học & đường dây USB-C = **`0.0000 mm³`** cản trở.

Thông số in chi tiết và hướng dẫn lắp ráp 7 ốc (bản siêu nhẹ) / 9 ốc (bản có nút hông) xem tại [`README_vi.md`](README_vi.md).
