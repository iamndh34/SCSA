# Kiểm chứng kết quả Perplexity — Prompt 2, 3, 4, 5, 6

*Ngày 07/11/2026. Các bài quan trọng đã được đọc nguyên văn trên arXiv; mask của SCSA được đối chiếu với code trong repo.*

## TL;DR

1. **Dạng toán `logit + τ·log p(j|i)` không mới.** Indirect Attention (2025) diễn giải bias attention đúng như vậy. Đây cũng là họ "relative position bias" quen thuộc. → **Không được claim "soft log-prior bias" là đóng góp.** Đóng góp chỉ có thể nằm ở **nguồn** của p, tức độ tin cậy ghép vùng giữa hai ảnh, và **hệ quả** của nó: nội suy liên tục giữa SCSA và attention toàn cục cho từng vùng.
2. **"Gating theo độ tin cậy" đã có, nhưng ở dạng cứng hoặc lùi về content:**
   - CACTI-F (CVIU 2025): ngưỡng cứng theo percentile cosine; dưới ngưỡng thì **giữ feature content**.
   - ASTAD (ECCV 2026): mask cứng theo nhãn ∧ ngưỡng attention, rồi trộn mềm bằng α, nhưng cũng **lùi về content**.
   - ReStyle3D: vùng không có cặp **lùi về style toàn cục** (cứng).
   - → Chưa thấy bài nào **lùi mềm về style toàn cục** dựa trên **độ tin cậy ghép vùng**. Khe hở này có thật nhưng hẹp.
3. **Bộ đánh giá là đóng góp chắc nhất.** Không tìm thấy (a) benchmark lệch nhãn tăng dần, cũng không có (b) bộ cặp ảnh chụp–tranh có nhãn tương ứng vùng, kể cả nhãn "không có cặp". DRAM chỉ có segmentation trên tranh.
4. **Perplexity sai nhiều**, cần cảnh giác:
   - Bịa một bài (MICE, arXiv 2607.22727; thực tế id này là một bài phân đoạn ảnh y tế).
   - Hai lần nói SCSA dùng mask mềm. Code xác nhận là mask cứng.
   - Thổi phồng CoCoDiff thành "soft attention theo cosine".

---

## Prompt 3 — Mask mềm theo độ tin cậy

| Bài | Kiểm chứng | Ý nghĩa |
|---|---|---|
| **Indirect Attention** ([2509.26015](https://arxiv.org/abs/2509.26015), arXiv 2025, chưa rõ venue) | ✅ Có thật. `S̃_ij = (q_i·k_j + f(P_ij))/√d_k`, với f là MLP học được theo offset vị trí. Tác giả tự nói đây là phép tương tự: *"interpret the attention bias f(Pij) as learning a log-prior over alignment positions, akin to log p(j\|i)"*, kèm câu "analogy is not exact". Ứng dụng: one-shot detection | Dạng toán log-prior **đã có**. p của họ là prior vị trí học được, không phải độ tin cậy ghép giữa hai ảnh |
| **MICE** (Perplexity ghi 2607.22727, ECCV 2026) | ❌ **Bịa / sai id.** arXiv 2607.22727 là bài *Trustworthy Medical Segmentation: Uncertainty-Aware U-Net…* | Bỏ. *Có thể có một bài MICE thật ở id khác; nếu muốn chắc, hỏi Perplexity link chính xác* |
| Differentiable Soft-Masked Attention ([2206.00182](https://arxiv.org/abs/2206.00182)) | ⚠️ Chưa đọc. Nhiều khả năng có thật (Athar et al. 2022, video segmentation) | Tiền lệ "mask xác suất trong attention", nhưng mask được học, không phải ghép giữa hai ảnh |
| Style Mixer (PG 2019) | ✅ Đã kiểm ở `03-…` | Độ tin cậy chỉ dùng để chọn cứng style |
| ELDiff, Uncertainty-Aware Attention (AAAI 2019) | ⚠️ Chưa đọc | Trùng thấp (uncertainty lúc train, không phải ghép giữa hai ảnh) |

## Prompt 4 — Vùng không có cặp

| Bài | Kiểm chứng (nguyên văn) | Cách xử lý | Lùi về đâu? |
|---|---|---|---|
| **CACTI / CACTI-F** ([2505.16360](https://arxiv.org/abs/2505.16360), **CVIU 2025**) | ✅ Cần mask ngữ nghĩa **cho cả hai ảnh**. AdaIN theo class chỉ cho *"each semantic class c present in both images"*. Filter: `s(i)=cos(V_c(i), V_s(m_i))`, `τ = percentile(s, 25%)`, dưới τ thì *"retain the original content features"*. SD 1.5, synthetic→real | **Ngưỡng cứng** theo similarity. Class không có trong ảnh style: **không nói** | **Content** |
| **ASTAD** ([2606.29286](https://arxiv.org/abs/2606.29286), **ECCV 2026**) | ✅ Training-free. Dùng prototype DINO từ mask synthetic, ghép NN bằng cosine. `M = M_sem ∧ M_stat` (M_stat là ngưỡng median+2·MAD trên attention, **cứng**). Trộn `h = h_style + (1−α)·h_content`, với `α_i = Σ_j M·A` là "spatial preservation score". Thêm AdaIN lai theo tỉ lệ pixel từng class. Domain: lái xe GTA→thực | Mask cứng + **trộn mềm** theo khối lượng attention còn lại, **không theo độ tin cậy ghép** | **Content** |
| ReStyle3D (SIGGRAPH 2025) | ✅ (xem `03-…`) | Nhị phân | **Style toàn cục** |
| Semantix (ICLR 2025) | ✅ (xem `03-…`) | Ngầm qua số hạng năng lượng màu/vị trí | Màu / vị trí |
| GW-OT for Semantic Correspondences ([2602.03105](https://arxiv.org/abs/2602.03105)), Shape-of-You ([2603.11618](https://arxiv.org/abs/2603.11618)) | ⚠️ Chưa đọc | Unbalanced/partial OT cho correspondence (không phải style transfer) | — |
| DSI2I, Exemplar-guided I2I, Contextual Loss | ⚠️ Chưa đọc. Bài cũ, trùng thấp | — | — |

**ASTAD là bài mới cần đặc biệt chú ý.** Nó training-free, ghép bằng DINO, có "soft-gated fallback", và đăng ở ECCV 2026. Điểm khác với mình: (a) cần nhãn có sẵn ở phía synthetic; (b) α đo khối lượng attention còn lại, không đo độ tin cậy ghép; (c) lùi về content chứ không về style toàn cục; (d) miền lái xe, không phải tranh.

**Không tìm thấy benchmark nào cho độ lệch nhãn tăng dần**, ở cả Prompt 4 lẫn Prompt 6.

## Prompt 5 — Bảng đối chiếu

Những điểm đã kiểm chứng và sửa lại so với Perplexity:

- **SCSA dùng mask cứng (đã xác nhận bằng code trong repo):** `scsa_nst.py:468` là `S.masked_fill_(mask < 0.5, _NEG)` với `_NEG = -finfo.max`. `third_party/stytr2_scsa/MultiAttention.py:148` cũng vậy. Perplexity nói "not a binary 0/−∞ mask" là **sai**.
- **CoCoDiff** (ICLR 2026, đọc nguyên văn v1):
  - Ghép bằng **argmax cứng** theo từng pixel trên feature UNet. Lớp/timestep được chọn bằng grid search PCK trên SPair-71k, tức có dùng keypoint người gán.
  - Tiêm feature: `feat[p_c] += w · attn[p_s*]`, với w là **vô hướng cố định** (0.6). Văn bản nói "scale theo cosine" nhưng **công thức không có**.
  - Không có ngưỡng, không có fallback, không có vùng.
  - **Có cite SCSA và dùng làm baseline** (SD 1.4: SCSA FID 18.67 / ArtFID 31.71; CoCoDiff 18.43 / 30.10).
  - → Perplexity thổi phồng CoCoDiff thành "soft similarity-weighted attention".
- StyleGallery cite SCSA (đã xác nhận trước đó). MAST 2021 và MAST 2026 là hai bài khác nhau (Perplexity nói đúng điểm này).

## Prompt 2 — Ghép vùng ảnh chụp ↔ tranh

- **Không có benchmark tương ứng vùng giữa ảnh chụp và tranh.** DRAM (CGF 2022) chỉ có segmentation trên tranh (718 ảnh test có nhãn). → Một bộ **cặp ảnh chụp–tranh có nhãn tương ứng vùng + nhãn "không có cặp"** sẽ là đóng góp dữ liệu thật.
- Cần cite:
  - **Deep Image Analogy** (SIGGRAPH 2017): tương ứng dày đặc giữa ảnh chụp và tranh/sketch, có từ trước khi có foundation model.
  - **Annotation-Free Semantic Segmentation with VFMs** (CVPR 2024, [2403.09307](https://arxiv.org/abs/2403.09307)): kết hợp SAM + CLIP + DINOv2, tức tiền lệ trực tiếp cho bước chia vùng và embedding của mình. ⚠️ *Chưa đọc full text.*
  - LCCo (ICCV 2023): co-segmentation bằng CLIP.
- ⚠️ Chưa kiểm chứng: các con số của ARTeFACT, CorrCLIPv2 (41.6 / 45.7 mIoU trên MESS), và "Quo Vadis, Visual ICL" (2606.10967).

## Prompt 6 — Reviewer (Reject 4/10): các điểm cần tiếp thu

1. **Phải định nghĩa và hiệu chỉnh p(j|i).** Khối lượng của transport plan không phải xác suất: nó phụ thuộc marginal, entropy và diện tích vùng. **Lỗi toán quan trọng:** khi p → 0 thì log p → −∞, tức quay lại đúng mask cứng mà mình muốn tránh.
   → **Cách sửa đề xuất:** trộn với phân phối đều theo độ tin cậy của từng vùng `c_i`:
   `p̃(j|i) = c_i · p_match(j|i) + (1 − c_i) · 1/N_s`, rồi đặt `bias = τ · log p̃(j|i)`.
   Khi `c_i = 1`, bias trở thành mask theo vùng (giống SCSA, nhưng mềm). Khi `c_i = 0`, bias là hằng số, tức attention toàn cục. Không bao giờ ra −∞, và tính chất nội suy được đảm bảo bằng cấu trúc công thức chứ không cần chỉnh tay. *Cần viết thành mệnh đề có chứng minh trong paper.*
2. **Độ mới hẹp:** đóng góp chỉ là "nguồn mới cho một dạng log-prior đã biết". Phải chứng minh bằng thực nghiệm rằng nguồn này tốt hơn các phương án đơn giản hơn.
3. **Ghép nhiều-một có thể gây "style bleeding".** Cần so với: one-to-one kèm lớp "không có cặp", k-NN, top-k mềm.
4. **Benchmark có thể bị nhiễu bởi các yếu tố khác:** phải kiểm soát diện tích vùng, tần suất class, độ giống về vai trò hình ảnh, và chất lượng segmentation trên tranh. Nếu không, benchmark chỉ chứng minh được rằng "SAM/DINO kém trên tranh".
5. **So với baseline tự động có cùng lượng thông tin đầu vào**, không chỉ so với SCSA có mask tay. Danh sách baseline xem bên dưới.
6. **Phải chứng minh trên cả CNN, Transformer và Diffusion.** Cần human study có khoảng tin cậy và độ đồng thuận giữa người chấm.

---

## Bức tranh độ mới, cập nhật lần 2

| Thành phần | Trạng thái | Bài đã có |
|---|---|---|
| Mask / vùng tự động | ❌ Đã có | ReStyle3D, ASTAD, StyleGallery, Semantix, Style Mixer |
| Fallback cho vùng không có cặp | ❌ Đã có (dạng cứng, hoặc mềm nhưng lùi về content) | ReStyle3D, CACTI-F, ASTAD, Semantix |
| Dạng `logit + log p(j\|i)` | ❌ Đã có | Indirect Attention, họ relative position bias |
| Độ tin cậy ghép vùng (khái niệm) | ❌ Đã có | Style Mixer, CACTI-F (cosine) |
| **Độ tin cậy ghép vùng → bias log-mixture → nội suy liên tục giữa vùng ↔ style toàn cục** | ✅ Chưa thấy | Gần nhất: ASTAD (trộn mềm về content, theo attention mass) |
| **Benchmark lệch nhãn tăng dần, đo riêng vùng có cặp / không có cặp** | ✅ Chưa thấy | — |
| **Cặp ảnh chụp–tranh có nhãn tương ứng vùng (kể cả "không có cặp")** | ✅ Chưa thấy | DRAM chỉ có segmentation trên tranh |
| Tự động + cắm được vào CNN / Transformer / Diffusion | ✅ Chưa thấy ở dạng tự động | SCSA (mask tay); các bài còn lại chỉ dùng diffusion |

## Đề xuất định vị lại

Cơ chế đứng một mình thì yếu (reviewer cho 4/10). Nên chuyển trọng tâm sang **bài toán + benchmark**, còn cơ chế là phương pháp đơn giản, có nguyên lý, kèm theo:

> **"Khi nhãn không khớp: benchmark và phương pháp cho semantic style transfer từ ảnh chụp sang tranh không cần mask."**
> - Đóng góp 1: **benchmark** cặp ảnh chụp–tranh có nhãn tương ứng vùng và mức lệch nhãn được kiểm soát. Đánh giá riêng vùng có cặp và vùng không có cặp.
> - Đóng góp 2: **phân tích** cách các phương pháp hiện có (SCSA + mask tự động, ReStyle3D, CACTI-F, ASTAD, CoCoDiff, StyleGallery) hỏng khi nhãn lệch.
> - Đóng góp 3: **bias log-mixture theo độ tin cậy** (công thức `p̃` ở trên), training-free, cắm được vào 3 loại backbone, kèm mệnh đề nội suy.

**Baseline cập nhật:** SCSA + mask tay (oracle) · SCSA + mask tự động (cứng) · ReStyle3D stage 1 · **CACTI-F** · **ASTAD** · CoCoDiff · StyleGallery · Semantix · Style Mixer · global (không mask) · DINO-NN + mask cứng · softmax-similarity mask (không OT).

**Rủi ro thực tế:** làm benchmark có nhãn tương ứng vùng tốn công gán nhãn. Ước lượng: vài trăm cặp × vài vùng mỗi cặp, có thể bán tự động bằng SAM rồi người duyệt lại. Đây là chi phí chính của hướng này.

## Việc tiếp theo (chưa code)
1. Đọc full text **ASTAD** và **Annotation-Free Semantic Segmentation**, vì đây là hai bài mới gần nhất.
2. Hỏi Perplexity link chính xác của **MICE** để biết có bài thật không.
3. Quyết định chọn hướng **benchmark-first** hay **method-first**, vì nó quyết định venue và khối lượng công việc.
4. (Vẫn còn) đối chiếu Google Scholar "Cited by" của SCSA, ReStyle3D và ASTAD.
