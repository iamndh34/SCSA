# proposal/ — Ý tưởng & brainstorming paper mới

Hướng hiện tại (07/11/2026): **nền StyleGallery** — ghép vùng theo độ tin cậy (bối cảnh 1 ảnh style; nội suy AD↔StyleGallery bằng bias log-mixture theo độ tin cậy), vùng không có cặp lùi mềm về style toàn cục, bền với cluster sai; kèm benchmark lệch nhãn + nhiễu mask. Xem `06-sure-va-ke-hoach.md`.

| File | Nội dung |
|---|---|
| `00-hoi-thoai-dinh-huong.md` | Hội thoại định hướng gốc (06–07/11/2026): từ chọn hướng đến chốt phương pháp và trường hợp lệch nhãn |
| `01-cited-by-scsa.md` | Kiểm tra các paper cite SCSA: có ai làm trùng chưa, cần thêm baseline gì |
| `02-perplexity-prompts.md` | Bộ prompt tìm kiếm trùng lặp để dán vào Perplexity |
| `03-kiem-chung-perplexity-tong-quan.md` | Kiểm chứng kết quả Prompt 1: ReStyle3D trùng một phần lớn, bảng độ mới cập nhật, định vị lại |
| `04-kiem-chung-prompt-2-6.md` | Kiểm chứng Prompt 2–6: log-prior bias đã có, ASTAD/CACTI-F gating, benchmark là đóng góp chắc nhất, đề xuất định vị lại |
| `05-cai-tien-stylegallery.md` | Đánh giá đổi nền sang StyleGallery: cơ chế, lỗ hổng tự nhận / bỏ ngỏ, cách đặt ý tưởng vào, rủi ro |
| `06-sure-va-ke-hoach.md` | SuRe (2511.06365): không trùng nhưng là baseline mạnh; StyleGallery không SOTA trên benchmark chuẩn; định vị + kế hoạch theo giai đoạn |
| `07-proposal-khac-phuc-scsa.md` | **Proposal báo cáo giảng viên (28/11/2026):** Soft-SCSA — 3 điểm yếu cùng gốc mặt nạ cứng (map tay, lệch nhãn → NaN/trung bình đều, giòn với map sai); prior hỗn hợp theo độ tin cậy cho attention + S-AdaIN; bộ test lệch nhãn/nhiễu; kế hoạch 12 tuần. Có thêm phần **Soft-SG** (đem độ tin cậy sang StyleGallery: mục 4.9, 5.6, RQ4/H4). Bản in: `07-…pdf` (15 trang A4), `07-…docx`; hình trong `img/` |
| `08-review-2026.md` | Rà soát 07 so với bài 2026 (29/11/2026): **MAST/LAMA trùng dạng prior log khối lượng theo vùng** → phải cite, thu hẹp claim; StyleID++ (đối thủ không cần vùng); bảng so với StyleGallery; 7 chỗ cần sửa trong 07 |
| `09-proposal-paper-thac-si.md` | **Bản nháp, chưa chốt**: proposal paper + luận văn (viết trước khi hỏi đáp; sẽ viết lại) |
| `10-chot-paper-hoi-dap.md` | Sổ ghi các quyết định qua hỏi đáp cho paper/luận văn; đặt lại phạm vi: đánh giá độc lập 6 hướng D1–D6 |

## Ba việc đầu tiên
- [x] Kiểm tra "Cited by" của SCSA (OpenAlex + web). *Còn phải đối chiếu lại trên Google Scholar.*
- [ ] Thử nhanh ~20 cặp ảnh: SAM 2 + DINO → SANet + SCSA, so với map vẽ tay
- [x] Viết proposal (bản báo cáo giảng viên: `07-…`)
