# SuRe (arXiv 2511.06365) và kế hoạch với nền StyleGallery

*Ngày 07/11/2026. Đã chốt: **StyleGallery làm nền chính**, không dùng SCSA làm nền phụ.*

---

## 1. SuRe — *Transfer the Style, Not the Semantics* (đã đọc nguyên văn bản v2)

- **Thông tin:** Tang et al. (Tsinghua AIR, PKU…). v1 ra 09/11/2025, v2 ra 31/10/2026. Chưa có venue. Code: github.com/XinR-Tang/SuRe.
- **Bài toán:** *"Semantic leakage refers to the unintended transfer of style semantics to the generated image"*. Nói đơn giản: vật thể trong tranh style bị "rò" sang ảnh kết quả. Tác giả cho rằng nguyên nhân là cặp key–value gốc trong self-attention gắn style với ngữ nghĩa.
- **Cơ chế:**
  - **V-Shuffle**: hoán vị ngẫu nhiên các token *value* của ảnh style theo chiều không gian (K giữ nguyên), `O_sh = softmax(QKᵀ/√d)·P·V`. Phân phối của value giữ nguyên, nhưng liên kết với vị trí và ngữ nghĩa bị phá.
  - **PRM**: hàm loss là `α_t·‖O_cs − O_nat‖ + (1−α_t)·mean_i‖O_cs − O_sh⁽ⁱ⁾‖`, với α_t tăng theo cosine (đầu quá trình dùng bản shuffle, cuối quá trình dùng bản gốc). Cộng thêm content loss trên Q. Nền là AD (Attention Distillation), tối ưu latent bằng Adam.
  - Chạy trên SD 1.5 / SDXL / SD3 / FLUX. Khoảng 48 s/ảnh, 4.5 GB VRAM với SD 1.5.
- **Không có:** ghép vùng, mask, độ tin cậy, xử lý vùng không có cặp. Nhiều ảnh style chỉ được nối K/V rồi shuffle, và chỉ đánh giá định tính.
- **Có cite StyleGallery** (*"constrains style matching via semantic correspondences"*) và CoCoDiff. Không cite SCSA hay ReStyle3D.

### ⚠️ Phát hiện quan trọng: trên benchmark chuẩn, StyleGallery không phải SOTA

Bảng 1 của SuRe (20 ảnh content COCO × 40 ảnh style WikiArt, SD 1.5):

| Phương pháp | ArtFID ↓ | FID ↓ | LPIPS ↓ | CFSD ↓ |
|---|---|---|---|---|
| **SuRe** | **21.71** | **13.83** | **0.462** | **0.205** |
| AD (CVPR'25) | 24.70 | 14.76 | 0.567 | 0.276 |
| CoCoDiff | 26.40 | 15.23 | 0.627 | 0.367 |
| **StyleGallery** | 27.61 | 17.89 | 0.464 | 0.226 |

→ Trên benchmark ảnh–ảnh thông thường, StyleGallery thua cả AD lẫn SuRe. **Vì vậy, cải tiến StyleGallery rồi đua ArtFID trên benchmark chuẩn là đánh vào nơi mình yếu nhất.** Paper phải thắng ở những tình huống mà **ghép vùng thật sự cần thiết** và các phương pháp không có vùng (SuRe, AD) không làm được.

### Mức trùng với kế hoạch
| Đóng góp dự kiến | Mức trùng với SuRe |
|---|---|
| (a) Ghép mềm theo độ tin cậy, OT many-to-one trên gallery | Không trùng |
| (b) Vùng không có cặp → style toàn cục | Không trùng |
| (c) Bền vững khi cluster sai | Không trùng |
| (d) Benchmark lệch nhãn | Không trùng. SuRe còn tự nhận là chưa có metric đo leakage |

**Câu phản biện reviewer chắc chắn sẽ hỏi:** *"SuRe chống leakage mà không cần mask, vậy cần ghép vùng làm gì?"* → Phải có câu trả lời bằng số đo, xem mục 3.

**Có thể kết hợp:** dùng V-Shuffle *bên trong từng vùng đã ghép*: giữ phân phối style của vùng đó nhưng phá liên kết vật thể. Lưu ý: bias attention về vùng đã ghép lại dùng chính cặp K–V gốc, tức đúng đường gây leakage theo SuRe. → Cần ablation riêng.

---

## 2. Định vị paper

> **Region-correct style transfer from a style gallery: khi tranh style không có đủ "vùng tương ứng" với ảnh content.**

Paper trả lời hai câu hỏi mà cả StyleGallery lẫn SuRe đều không trả lời:
1. **Vùng nào lấy style từ đâu**, khi bộ nhãn của content và style không khớp, hoặc khi cluster sai?
2. **Đánh giá thế nào** cho đúng: theo từng vùng, tách riêng vùng có cặp và vùng không có cặp.

**Đóng góp, xếp theo độ chắc:**
1. **Benchmark** lệch nhãn và nhiễu mask có kiểm soát, cùng metric theo vùng: độ đúng style theo vùng (region-style fidelity), leakage, và chất lượng vùng không có cặp. *Chưa ai làm. SuRe cũng tự nhận thiếu metric leakage.*
2. **Module ghép vùng theo độ tin cậy** cho StyleGallery:
   - OT many-to-one trên **toàn bộ các vùng của mọi ảnh style trong gallery** → độ tin cậy `c_i`.
   - Bias log-mixture `p̃(j|i) = c_i·p_match(j|i) + (1−c_i)/N_s` trong masked attention, và trọng số `c_i` cho từng cặp trong L_RSL.
   - Vùng có độ tin cậy thấp **lùi về style toàn cục** một cách liên tục.
3. **Phân tích**: cho thấy StyleGallery hỏng khi cluster sai (hạn chế tác giả tự nhận), SuRe/AD hỏng ở độ đúng theo vùng, và module khắc phục cả hai.

## 3. Thắng ở đâu, thắng ai

| Tình huống | Ai dễ thua | Metric |
|---|---|---|
| Content có vùng mà style không có (lệch nhãn 25 → 90%) | StyleGallery (vùng không có đích), ReStyle3D (lùi cứng) | Chất lượng vùng không có cặp, độ hài hoà với tông chung |
| Cluster sai (nhiễu mask có kiểm soát) | StyleGallery (tác giả tự nhận) | Độ suy giảm khi tăng mức nhiễu |
| Cần "trời lấy style trời, cây lấy style cây" | SuRe, AD, StyleID (không có vùng) | **Region-style fidelity**: so Gram/VGG từng vùng với vùng style tương ứng |
| Gallery nhiều ảnh, mỗi ảnh có vùng khác nhau | StyleGallery (gộp không rõ ràng), SuRe (chỉ nối) | Kết quả theo số ảnh style 1/2/3/5 |
| Benchmark chuẩn COCO × WikiArt | — | **Chỉ cần không tụt** so với StyleGallery; không đặt mục tiêu thắng SuRe |

**Baseline:** StyleGallery (nền) · **SuRe** · AD · CoCoDiff · StyleID · ReStyle3D stage 1 · (ASTAD, CACTI-F nếu có code) · StyleGallery + SAM (tuỳ chọn có sẵn của họ).

---

## 4. Kế hoạch theo giai đoạn

### Giai đoạn 0 — Hoàn tất khảo sát (hiện tại, chưa code)
- [ ] Google Scholar: "Cited by" của StyleGallery và SuRe, xem có ai làm ghép vùng / lệch nhãn chưa.
- [ ] Đọc nhanh code StyleGallery (đặc biệt phần ghép vùng, vì paper mô tả không rõ) và code SuRe.
- [ ] Viết **proposal 2 trang** (`07-proposal.md`): bài toán, câu hỏi nghiên cứu, đóng góp, benchmark, baseline, rủi ro.

### Giai đoạn 1 — Tái hiện và chẩn đoán (**cổng go/no-go**)
- Chạy StyleGallery và SuRe trên Colab với **khoảng 30 cặp chẩn đoán** tự chọn: lệch nhãn rõ (content có sông/trời, tranh không có), cluster dễ sai (núi che hồ, theo đúng ví dụ tác giả nêu).
- **Go** nếu StyleGallery hỏng thấy rõ ở vùng không có cặp hoặc khi cluster sai, **và** SuRe sai style theo vùng. **No-go** nếu cả hai đều ổn → quay lại tìm hướng khác trước khi tốn thêm công.
- Ước lượng ngân sách GPU: khoảng 30–50 s/ảnh × số cấu hình.

### Giai đoạn 2 — Benchmark
- Cặp ảnh chụp–tranh với mức lệch nhãn 0 / 25 / 50 / 75 / 90%. Kiểm soát diện tích vùng và tần suất class, theo đúng yêu cầu của reviewer ở `04-…`.
- Nhãn vùng: dùng SAM tạo sẵn rồi người duyệt. Gắn thêm nhãn "không có cặp".
- Metric theo vùng: region-style fidelity, leakage (dùng DINOv2/CLIP để phát hiện vật thể style bị rò), chất lượng vùng không có cặp. Kèm human study nhỏ.

### Giai đoạn 3 — Phương pháp và ablation
- Mask cứng ↔ mềm. Hungarian ↔ OT many-to-one. Có ↔ không có fallback toàn cục. Quét τ. Có ↔ không có V-Shuffle trong vùng. DINOv2 ↔ CLIP ↔ trộn.

### Giai đoạn 4 — Thực nghiệm đầy đủ và viết bài

## 5. Rủi ro còn lại
- **Bỏ SCSA thì mất claim "nhiều kiến trúc"**, trong khi SuRe chạy được trên 4 backbone. Reviewer có thể hỏi module có dùng được trên SD3/FLUX không. → Nếu còn sức, thử thêm một backbone DiT. Không bắt buộc.
- **StyleGallery chậm** (backprop 150 bước) → benchmark tốn GPU.
- **Bị làm trùng:** StyleGallery và SuRe đều mới, có code; nhóm của SuRe có thể làm bản "theo vùng". → Nên đi nhanh qua Giai đoạn 1.

---

## 6. Cập nhật: chỉ làm bối cảnh **1 ảnh style** (07/11/2026)

**Hệ quả:**
- Ưu thế chính của StyleGallery (gallery nhiều ảnh style) **không còn tác dụng**. Đóng góp "OT many-to-one trên gallery" và mục "kết quả theo số ảnh style 1/2/3/5" **bị bỏ**.
- Trong bối cảnh 1 ảnh style, SOTA trên benchmark chuẩn là **SuRe** (ArtFID 21.7), rồi **AD** (24.7). StyleGallery chỉ đạt 27.6.

**Quan sát quan trọng:** theo công thức trong paper, **StyleGallery về bản chất là AD có mask theo vùng**:
- L_RSL = L1 giữa đầu ra attention của ảnh sinh và đầu ra attention lấy K/V từ ảnh style. Đây chính là dạng loss của AD, chỉ thêm mask theo vùng (cứng).
- Content loss họ dùng nguyên của AD (*"we use the content loss from AD"*).
- *Cần xác nhận trong code.*

→ Ở bối cảnh 1 ảnh style, **AD (không mask) thắng StyleGallery (có mask cứng)**. Đây là bằng chứng ủng hộ giả thuyết của mình: **mask cứng theo cluster đang gây hại**, do cluster sai hoặc vùng không có cặp.

**Câu chuyện mới, gọn hơn:**
> AD (toàn cục) và StyleGallery (vùng cứng) là **hai đầu của cùng một công thức**. Bias/trọng số log-mixture theo độ tin cậy `c_i` nội suy giữa hai đầu đó cho từng vùng:
> - `c_i = 0` với mọi vùng → AD.
> - `c_i = 1` với mọi vùng → StyleGallery.
> - Kỳ vọng: **không kém hơn bên tốt hơn trong hai bên** ở benchmark chuẩn, và **thắng rõ** ở benchmark lệch nhãn / nhiễu mask.
>
> SuRe cũng xây trên AD, nên V-Shuffle/PRM có thể cắm thêm vào → "SuRe có ý thức vùng" là cấu hình mạnh nhất cần thử.

**Nền:** vẫn dùng **code StyleGallery** (vì có sẵn pipeline chia và ghép vùng), nhưng hiểu nó là "AD + vùng". **Baseline bắt buộc:** AD (đầu c=0), StyleGallery (đầu c=1), SuRe (SOTA), CoCoDiff, StyleID, ReStyle3D stage 1.

**Lưu ý:** hai đầu chỉ trùng khớp đúng khi các thiết lập khác giống nhau (DDIM inversion, số bước, lớp attention). StyleGallery và AD có thể khác nhau ở những điểm này → cần kiểm tra trong code trước khi viết claim "khôi phục được AD và StyleGallery".
