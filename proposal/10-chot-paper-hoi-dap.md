# Chốt hướng paper + luận văn qua hỏi đáp

*Bắt đầu 29/11/2026. Mỗi quyết định ghi kèm lý do. Proposal paper chỉ viết sau khi chốt xong các mục chính. `09-…` là bản nháp viết trước khi hỏi, sẽ viết lại.*

## Đã chốt

| # | Câu hỏi | Quyết định | Ghi chú |
|---|---|---|---|
| 0a | Nơi đăng | Hội nghị tầm trung (BMVC, WACV, ICIP…), sau đó mở rộng tạp chí | |
| 0b | Tài nguyên | Mac + Colab Pro | |
| 0c | Thời gian | Khoảng 12 tháng | |
| 0d | Ngôn ngữ proposal | Tiếng Việt, kèm câu đóng góp tiếng Anh | |
| 1 | Trọng tâm paper | **(b) Benchmark + phân tích là chính**; phương pháp là baseline có nguyên lý | Không phụ thuộc việc phương pháp phải thắng; né phần trùng với MAST |
| 2 | Nền phương pháp | **(c) SCSA (SANet, StyTr2) + StyleID cho paper đầu; StyleGallery cho bản tạp chí và chương luận văn** | Rẻ, đã có code chạy trên Mac |
| 3 | Yêu cầu luận văn | **Cần có paper đã nộp** (chưa bắt buộc được nhận); **làm một mình** | Khối lượng gán nhãn phải vừa sức một người |
| 2' | Một nền hay nhiều | **Một nền = SCSA, trên hai backbone SANet + StyleID** (StyleGallery chỉ là phương pháp được đánh giá) | Người dùng yêu cầu một nền |
| 4 | Baseline | **Ổn** với danh sách: họ SCSA 4 biến thể (nhãn tay, vùng tự động cứng, lùi cứng toàn cục, giữ nội dung), StyleGallery, backbone gốc, SuRe, AD; tuỳ chọn MAST, StyleID++, CoCoDiff, ReStyle3D | Các mục ghi "cần kiểm tra code" phải tra trước |

## Đặt lại phạm vi (29/11/2026)

Người dùng: *"đừng quan tâm gì đến context trong thư mục này, đây là nghiên cứu độc lập để coi hướng làm nào khả thi"*. → Các quyết định 1–4 chỉ áp cho **hướng D1**. Trước khi chốt, đánh giá độc lập 6 hướng theo cùng tiêu chí (độ mới, độ đông 2025–26, GPU trên Colab, sức một người trong 12 tháng, hợp hội nghị tầm trung, đủ dày cho luận văn):

- D1 Lệch nhãn trong semantic style transfer
- **D2 Đo rò ngữ nghĩa (người dùng đang quan tâm nhất)**
- D3 Kiểm chứng thước đo style transfer so với người
- D4 Video style transfer không train
- D5 Attention style transfer hiệu quả ở độ phân giải cao
- D6 Style transfer không train trên FLUX/DiT

Việc tra tài liệu được chuyển sang **một phiên khác, độc lập**, bằng một prompt dán trực tiếp trong chat (các nhánh tra trong phiên này đã dừng theo yêu cầu). Kết quả mang về sẽ được đối chiếu và kiểm chứng ở đây.

## Đang hỏi

- Benchmark: quy mô phần cặp thật có nhãn tay.
- Danh sách phương pháp đưa vào phân tích.
- Hạn nộp đầu tiên.
- Miền dữ liệu.
