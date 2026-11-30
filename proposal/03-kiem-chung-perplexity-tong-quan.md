# Kiểm chứng kết quả Perplexity — Prompt 1 (tổng quan)

*Ngày 07/11/2026. Kết quả Perplexity được đối chiếu bằng cách đọc trực tiếp các trang arXiv.*

## TL;DR

- **Đã có bài làm trùng một phần lớn: ReStyle3D (SIGGRAPH 2025).** Bài này tự động tạo mask bằng open-vocabulary segmentation, ghép vùng giữa hai ảnh, cho vùng không có cặp chú ý toàn ảnh style, và training-free. → Hai ý **"tự động tạo mask"** và **"vùng không có cặp lùi về attention toàn cục"** **không còn mới**.
- **Phần còn trống, hẹp hơn trước:** (1) độ tin cậy liên tục → mask mềm trong attention, nội suy giữa SCSA và attention thường; (2) ghép vùng theo embedding/vai trò thay vì theo trùng tên nhãn, để xử lý lệch nhãn; (3) miền ảnh chụp ↔ tranh và một bộ đánh giá lệch nhãn; (4) cắm được vào cả CNN/Transformer chứ không chỉ diffusion.
- **Mức contribution hiện tại: trung bình, có nguy cơ bị chê "incremental".** Reviewer có thể nói "đây chỉ là ReStyle3D + SCSA + trọng số mềm". Muốn đứng được, cần chứng minh bằng thực nghiệm rằng mask mềm thắng rõ mask cứng trong trường hợp lệch nhãn.

---

## Đối chiếu từng bài

### 1. ReStyle3D — *Scene-Level Appearance Transfer with Semantic Correspondences* ([arXiv 2502.10377](https://arxiv.org/abs/2502.10377))
**SIGGRAPH 2025** (Perplexity ghi nhầm là preprint). Nhóm Stanford/NVIDIA/Zillow. Không cite SCSA.

| Câu hỏi | Bài viết nói gì (đã đọc nguyên văn) |
|---|---|
| Mask | ODISE (open-vocabulary panoptic), không cần tập nhãn định sẵn → **tự động** |
| Ghép vùng | **Theo trùng lớp ngữ nghĩa**: `M(i,j)=1` nếu hai vùng cùng class. Không dùng Hungarian/OT. Nhiều-nhiều: nếu style có nhiều instance cùng class thì softmax tự chia attention |
| Mask cứng hay mềm | **Cứng (0/1)**: `softmax((QKᵀ/√d) ⊙ M)·V`. *Lưu ý: nhân 0/1 vào logit cho giá trị 0 chứ không phải −∞, nên vùng "cấm" vẫn nhận một ít trọng số. Cần kiểm tra lại trong code.* |
| Vùng không có cặp | *"Regions without semantic matches attend to the entire style image to preserve global harmony."* Có ablation so với giữ nguyên ảnh gốc |
| Backbone | Chỉ SD 1.5 (thêm refine bằng SDXL). Stage 1 training-free; stage 2 (đa góc nhìn) có train |
| Miền dữ liệu | **Nội thất / virtual staging** (vật liệu, màu đồ đạc), không phải tranh nghệ thuật. Tự ghi hạn chế: "Small objects are missed by the segmentation model" |
| Baseline | StyleID, Cross-Image-Attention, IP-Adapter |

**Ý nghĩa:** đây gần như chính là phản biện "open-vocab seg + SCSA" đã nêu trong `00-…` (mục 4), và đã có người làm, đăng ở SIGGRAPH. **Bắt buộc dùng làm baseline và phải phân biệt rõ.**

### 2. Style Mixer — *Semantic-aware Multi-Style Transfer Network* ([arXiv 1910.13093](https://arxiv.org/abs/1910.13093))
**Pacific Graphics 2019** (Huang, Zhang, Liao).
- Chia vùng tự động bằng K-means trên feature VGG relu4_1 (kèm vị trí).
- **Có tính "correspondence confidence"**: `conf_i = Σ_j S_ij·M_ij`, với M là softmax attention.
- Nhưng confidence **chỉ dùng để chọn cứng một style cho mỗi vùng** (argmax giữa nhiều ảnh style). Nó không biến thành bias/mask mềm trong attention. Mạng có train. Không có cơ chế cho vùng không có cặp.

**Ý nghĩa:** khái niệm "độ tin cậy ghép vùng" đã có từ 2019, nên không được trình bày nó như phát minh mới. Điểm khác của mình là **dùng độ tin cậy để điều chỉnh liên tục attention** chứ không phải để chọn cứng. Phải cite.

### 3. Semantix — *Energy-Guided Sampler for Semantic Style Transfer* ([arXiv 2503.22344](https://arxiv.org/abs/2503.22344))
ICLR 2025 (theo comment của tác giả trên arXiv, chưa xác minh trên OpenReview).
- Correspondence từng pixel bằng feature UNet (kiểu DIFT), nearest-neighbour, cộng thêm position encoding.
- Mask vùng tự động: k-means trên self-attention.
- **Có nhắc đến trường hợp tương ứng yếu:** *"when semantic correspondence is weak… the style is injected based on the other correlations, e.g., color information or positional information."* Đây là một hình thức xử lý vùng không có cặp, nhưng ngầm qua các số hạng năng lượng, không có độ tin cậy tường minh.
- Chỉ dùng được với diffusion (SD 1.5).

### 4. Eye-for-an-eye ([arXiv 2406.07008](https://arxiv.org/abs/2406.07008))
WACV 2026 (chưa xác minh do trang bị chặn 403).
- Bài toán là **chuyển ngoại hình vật thể**, không phải style transfer từ tranh. Mask chỉ dùng để tách foreground vật thể.
- Ghép dày đặc bằng argmax cosine; thay feature cứng. Không có độ tin cậy, không có vùng không có cặp.
- **Trùng thấp.** Chỉ cite trong related work về correspondence.

### 5. RegionRoute ([arXiv 2602.19254](https://arxiv.org/abs/2602.19254))
**Perplexity mô tả sai.** Bài này không có ảnh style: style là một cụm từ trong prompt (vd. "pixel-art style"), mạng train trên Flux.1-Kontext để đặt style vào đúng vật thể. **Không liên quan**, bỏ qua.

### 6. CoCoDiff, SCSA, MAST 2026
Đã phân tích trong `01-cited-by-scsa.md`. **Perplexity sai ở điểm:** nói SCSA dùng "soft/continuous-sparse attention rather than a hard mask". Thực tế SCSA dùng **mask cứng 0/−∞**; chữ "continuous" chỉ nói về SCA (attention trong cùng vùng), không phải mask mềm.

---

## Bảng độ mới, cập nhật

| Thành phần ý tưởng | Đã có ở đâu | Còn mới? |
|---|---|---|
| Tự động tạo mask / vùng | ReStyle3D, Semantix, StyleGallery, CoCoDiff, Style Mixer | ❌ Không |
| Vùng không có cặp → attention toàn ảnh style | ReStyle3D (có ablation), Semantix (ngầm) | ❌ Không |
| Khái niệm "độ tin cậy ghép vùng" | Style Mixer 2019 (dùng để chọn cứng) | ⚠️ Khái niệm đã có |
| **Độ tin cậy → bias log-prob liên tục trong attention**, nội suy giữa SCSA và attention thường cho từng vùng | Chưa thấy | ✅ Có vẻ mới. *Chưa chạy Prompt 3 để kiểm tra rộng hơn* |
| **Ghép theo embedding/vai trò** (CLIP/DINO + Hungarian/OT) thay vì trùng tên lớp, nhờ đó ghép được khi lệch nhãn | ReStyle3D ghép theo trùng class; Semantix/CoCoDiff ghép từng pixel | ✅ Mới một phần |
| Miền **ảnh chụp ↔ tranh** + đo ghép vùng theo trường phái (DRAM) | ReStyle3D làm nội thất; các bài còn lại không đo riêng | ✅ Mới (về mặt đánh giá) |
| **Bộ đánh giá lệch nhãn tăng dần** | Chưa thấy | ✅ Có vẻ mới. *Chưa chạy Prompt 4* |
| Cắm được vào CNN / Transformer / Diffusion | SCSA (nhưng cần mask tay); các bài còn lại chỉ dùng diffusion | ✅ Mới khi kết hợp với mask tự động |

## Định vị lại

> **"Ghép vùng có xác suất thay cho mask vẽ tay: từ mask cứng theo nhãn đến attention mềm theo độ tin cậy, cho style transfer từ ảnh chụp sang tranh khi nhãn không khớp."**

Câu chuyện chính nên xoay quanh **trường hợp lệch nhãn**. ReStyle3D và SCSA đều chỉ có hai trạng thái: khớp nhãn thì dùng mask cứng, không khớp thì dùng attention toàn cục. Mình đề xuất một **phổ liên tục** giữa hai trạng thái đó, và một **bộ đánh giá** để chứng minh phổ liên tục tốt hơn.

**Baseline bắt buộc, cập nhật:** SCSA + map vẽ tay (giới hạn trên) · SCSA + NACLIP/ODISE với mask cứng · **ReStyle3D stage 1** (bỏ phần multi-view) · StyleGallery · CoCoDiff · Semantix · MAST 2026.

**Ablation quan trọng nhất:** mask cứng theo trùng class (kiểu ReStyle3D) / mask cứng + fallback toàn cục / **mask mềm theo độ tin cậy**, chạy trên tập có độ lệch nhãn 0% → 50% → 90%.

## Việc tiếp theo (vẫn chưa code)
1. Chạy **Prompt 3** (mask mềm theo độ tin cậy). Đây là trụ cột còn lại, cần kiểm tra kỹ nhất.
2. Chạy **Prompt 4** (vùng không có cặp / bộ đánh giá lệch nhãn).
3. Đọc full text **LDM-styler** và **SSDAF-Net**. Kiểm tra code ReStyle3D (restyle3d.github.io) xem mask áp vào logit thế nào.
4. Đối chiếu Google Scholar "Cited by" của SCSA và của ReStyle3D.
