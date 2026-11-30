# Cải tiến StyleGallery thay vì SCSA?

*Ngày 07/11/2026. StyleGallery được đọc nguyên văn từ arXiv v2 (2603.10354) và README của code. Bản PDF của CVPR bị chặn (403), nên chưa đối chiếu được với bản camera-ready.*

## Trả lời ngắn

**Được, và có lẽ là nền tốt hơn**, với một điều kiện: **đóng góp nên là một module chung, thử trên cả StyleGallery lẫn SCSA**, chứ không phải "StyleGallery v2".

Vì sao nên đổi nền:
- Đổi sang StyleGallery thì không còn phải claim "tự động tạo mask". Bài nền đã có sẵn tính năng này, nên vùng trùng lớn nhất với ReStyle3D/ASTAD tự biến mất.
- Những lỗ hổng tác giả **tự thừa nhận** hoặc **bỏ ngỏ** trùng khớp với các ý mình đã có: vùng không có cặp, mask cứng, ghép sai khi cluster sai, và cách gộp nhiều ảnh style.
- Code dùng license MIT, chạy SD 1.5, khoảng 30 s/ảnh trên RTX 4090 → **Colab chạy được**.

---

## StyleGallery hoạt động thế nào (đã kiểm chứng)

1. **Chia vùng:** DDIM inversion 15 bước → lấy feature UNet trộn theo timestep (trọng số sigmoid) → PCA + K-means (K tối đa 10) → gộp các cluster có khoảng cách ngữ nghĩa dưới ngưỡng 0.85 → tách/gộp lại theo depth → xoá điểm lẻ. Có tuỳ chọn dùng SAM.
2. **Ghép vùng:** `Similarity = 0.25·cos(thống kê) + 1·cos(DINOv2) + 0.125·cos(đường tròn bao)`. **Không nói rõ cách gán**: one-to-one hay many-to-one, có argmax hay Hungarian không. Không có ngưỡng, **không có độ tin cậy**.
3. **Truyền style:** lấy Q/K/V từ 6 lớp self-attention cuối, mask **xoá về 0** các điểm không liên quan (cứng). Hàm loss: `L = L_RSL (L1 giữa attention từng cặp vùng) + 0.26·L_GCL (L1 trên Q content)`. Cập nhật latent bằng gradient trong 150 bước (khoảng 30 s; với LCM/Hyper-SD là 28 bước, khoảng 8 s).
4. **Kết quả:** thắng 9 baseline ở cả 5 metric, nhưng cách biệt nhỏ (ArtFID 24.54 so với 25.80 của StyTr²). Chỉ chạy một lần, không có phương sai. SCSA chỉ được so định tính (dùng kết quả có sẵn trong repo của SCSA). **Không so với ReStyle3D, CoCoDiff hay Semantix.**

## Lỗ hổng của StyleGallery

### Tác giả tự thừa nhận (Mục 5, Phụ lục F, Mục 4.5)
- *"Incorrect cluster masks can cause partially broken stylization"*
- Khi ảnh có cấu trúc phức tạp hoặc trừu tượng (núi che hồ hay mây), các vùng khác nhau có thể bị gộp chung một cluster.
- *"the potential for unexpected semantic leakage remains"*
- Kém với style trừu tượng hoặc mơ hồ. Cách khắc phục họ đề xuất: dùng mask người dùng hoặc SAM, tức là quay lại cần mask ngoài.

### Bỏ ngỏ, không nhắc tới
- **Vùng content không có cặp:** không có dòng nào nói về trường hợp này. Theo suy luận: L_RSL không có đích cho vùng đó, nên vùng chỉ nhận content loss → style yếu hoặc bị ghép bừa.
- **Cách gán và gộp nhiều ảnh style:** paper nói hỗ trợ một "gallery" ảnh style, nhưng không mô tả cluster của nhiều ảnh được gộp thế nào. Cũng không có kết quả theo số lượng ảnh style (1/2/3/5).
- **Số hạng hình học luôn bật** dù văn bản nói chỉ dùng "khi tương ứng ngữ nghĩa yếu" → dễ ghép sai khi bố cục hai ảnh khác nhau.
- **Phụ lục C tự nhận:** chỉ dùng DINOv2 thì ghép sai. Độ chính xác ghép khoảng 89%, chấm bằng tay.

### Điểm yếu về đánh giá (suy luận)
Chỉ chạy một lần, user study có 10 ảnh và không kiểm định thống kê. FID tính trên khoảng 8 ảnh style mỗi loại. Hướng của metric "Style" (cao hay thấp là tốt) mơ hồ. Một số công thức không khớp văn bản: Eq. 7 cộng trên mọi cặp (i,j) dù văn bản nói chỉ cặp đã ghép; Eq. 10 là gradient thường dù văn bản nói Adam. → **Cần chạy lại code để tái hiện Table 1 trước khi tin các con số.**

---

## Ý tưởng đã có, đặt vào StyleGallery

| Lỗ hổng của StyleGallery | Cải tiến | Cách đo |
|---|---|---|
| Không xử lý vùng không có cặp | Thêm đích **style toàn cục** cho vùng có độ tin cậy thấp, trộn liên tục theo `c_i` | Benchmark lệch nhãn 0 → 90%, đo riêng vùng có cặp / không có cặp |
| Mask cứng (xoá về 0) + ghép không có độ tin cậy | **`p̃(j|i) = c_i·p_match + (1−c_i)/N_s`**, dùng làm bias trong masked attention **và** làm trọng số cho từng cặp trong L_RSL | So mask cứng / mềm. **Thí nghiệm nhiễu mask**: làm hỏng cluster có kiểm soát, đo độ suy giảm |
| *"Incorrect cluster masks → broken stylization"* (tác giả tự nhận) | Mask mềm **giảm hại khi cluster sai**: vùng ghép không chắc tự lùi về style toàn cục thay vì lấy nhầm style | Đây là thí nghiệm "đánh trúng điểm yếu tác giả tự nhận", rất có sức thuyết phục |
| Không mô tả cách gán / gộp nhiều ảnh style | **OT many-to-one trên tập vùng của tất cả ảnh style** (gộp gallery một cách tự nhiên) | Kết quả theo số ảnh style 1/2/3/5, ảnh hưởng của thứ tự ảnh |
| Số hạng hình học luôn bật | Đưa hình học vào chi phí OT có trọng số theo độ tin cậy ngữ nghĩa, hoặc ablation bỏ hẳn | Tập con có bố cục khác nhau |

## Rủi ro khi đổi nền

1. **Mất claim "cắm được vào nhiều kiến trúc".** StyleGallery chỉ chạy trên diffusion, cụ thể SD 1.5 UNet ("6 lớp cuối"). → **Cách giải quyết:** trình bày module là chung, rồi thử trên **2 nền**: StyleGallery (diffusion, mask tự động) và SCSA (CNN/Transformer, dùng mask tự động của mình). Như vậy giữ được tính tổng quát, và bài không bị xem là "bản vá cho một paper".
2. **Bài nền mới (CVPR 06/2026) và có code public** → rất có thể nhóm khác cũng đang cải tiến nó. Bài *"Transfer the Style, Not the Semantics"* ([arXiv 2511.06365](https://arxiv.org/abs/2511.06365)) được cho là có cite StyleGallery và xử lý đúng chuyện "semantic leakage". ⚠️ *Chưa kiểm chứng: id 2511 có trước StyleGallery (2603), nên có thể chỉ bản sửa sau mới cite.* → Cần đọc bài này.
3. **Chi phí chạy:** cần backprop qua UNet 150 bước, khoảng 30 s/ảnh trên 4090. Trên Colab (L4/A100) sẽ chậm hơn hoặc tương đương. Benchmark lệch nhãn × nhiều baseline × nhiều mức lệch sẽ ra hàng nghìn lần chạy. → **Ước lượng ngân sách GPU trước.** Trên Mac MPS gần như không khả thi cho thực nghiệm chính.
4. **Rủi ro tái hiện:** công thức không khớp văn bản, và README coi depth/SAM là tuỳ chọn trong khi paper mô tả bước depth là mặc định. Có thể không tái hiện được Table 1.
5. **Cách biệt của StyleGallery so với baseline vốn nhỏ** → cải tiến của mình trên benchmark gốc của họ có thể không thấy rõ. Phải thắng ở **benchmark lệch nhãn** và **thí nghiệm nhiễu mask**, là nơi lỗ hổng lộ ra.

## Định vị đề xuất

> **Confidence-aware region correspondence cho semantic style transfer không cần mask: xử lý vùng không có cặp và cluster sai.**
> - Module: ghép OT many-to-one trên gallery → độ tin cậy `c_i` → bias log-mixture `p̃` (trong attention) + trọng số loss (trong guidance).
> - Thử trên: **StyleGallery** (diffusion, nền chính) + **SCSA** (CNN/Transformer).
> - Benchmark: độ lệch nhãn tăng dần + mức nhiễu mask tăng dần.
> - Baseline: StyleGallery gốc, SCSA + mask tự động, ReStyle3D (stage 1), ASTAD, CACTI-F, CoCoDiff, Semantix.

## Việc tiếp theo (chưa code)
1. Đọc *"Transfer the Style, Not the Semantics"* (2511.06365). Đây là đối thủ trực tiếp ở mảng "semantic leakage".
2. Tìm các bài cite StyleGallery trên Google Scholar (bài mới từ 03/2026, nên còn ít).
3. Ước lượng ngân sách Colab: số lần chạy × 30–60 s.
4. Quyết định: **StyleGallery làm nền chính + SCSA làm nền phụ**, hay chỉ StyleGallery.
