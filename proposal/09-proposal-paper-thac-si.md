---
title: "Khi nhãn không khớp: ghép vùng theo độ tin cậy cho Semantic Style Transfer"
subtitle: "Proposal nghiên cứu cho paper hội nghị và luận văn thạc sĩ"
date: "29/11/2026"
---

> **BẢN NHÁP, CHƯA CHỐT.** Viết trước khi hỏi đáp với người dùng; sẽ viết lại sau khi chốt hướng (29/11/2026).

*Tên tiếng Anh dự kiến:* **When Labels Don't Match: Confidence-Aware Region Correspondence for Semantic Style Transfer**

*Bối cảnh:* hội nghị tầm trung (BMVC, WACV, ICIP) cho paper đầu; một bản tạp chí mở rộng; luận văn thạc sĩ trong 12 tháng; tài nguyên là Mac và Colab Pro. Proposal học phần (`07-…`) là bản rút gọn của phần phương pháp; tài liệu này là kế hoạch nghiên cứu đầy đủ. *Mọi con số gắn với đề tài là mục tiêu hoặc ước lượng, chưa phải kết quả.*

---

## 0. Tóm tắt điều hành

| | |
|---|---|
| **Bài toán** | Semantic style transfer cần biết vùng nào của ảnh lấy style từ vùng nào của tranh. Ngoài đời, ảnh chụp và tranh **hiếm khi có cùng bộ nhãn**: ảnh có sông, tranh không vẽ sông |
| **Khoảng trống** | Mọi phương pháp hiện có chỉ có hai trạng thái: khớp thì dùng mặt nạ cứng, không khớp thì hỏng (SCSA), giữ nguyên nội dung (MAST, ASTAD) hoặc lùi cứng về toàn cục (ReStyle3D). **Chưa có benchmark nào** đo riêng vùng không có cặp |
| **Đóng góp** | (C1) phân tích có hệ thống việc lệch nhãn, kể cả lỗi âm thầm của SCSA; (C2) benchmark lệch nhãn và nhiễu mặt nạ có nhãn tương ứng vùng; (C3) prior theo độ tin cậy đã hiệu chỉnh, cắm được vào attention feed-forward, attention diffusion và loss chưng cất attention; (C4) đánh giá trên 3–4 backbone |
| **Nơi nộp** | Chính: **BMVC 2027** (hạn dự kiến cuối 5/2027). Dự phòng: **WACV 2028** vòng 1 (dự kiến 6–7/2027). Mở rộng: tạp chí (Computers & Graphics, The Visual Computer, Neurocomputing) |
| **Tài nguyên** | Mac cho SANet/StyTr2 và trích đặc trưng; Colab Pro khoảng 30 giờ GPU cho paper đầu, thêm khoảng 20 giờ cho bản tạp chí |
| **Cổng quyết định** | Cuối tháng 2: nếu mặt nạ mềm không thắng rõ lùi cứng và giữ nội dung trên 20 cặp thử → chuyển sang paper **benchmark + phân tích** (vẫn đăng được), phương pháp thành baseline |

---

## 1. Bài toán và động lực

### 1.1 Semantic style transfer hiện nay

*Attention-based style transfer* (SANet, StyTr2, StyleID) cho mỗi điểm ảnh lấy style từ những điểm tranh "giống" nó. Khi ảnh và tranh cùng chủ đề, cách này lấy nhầm vùng: vách núi lấy màu trời. Ba nhánh giải quyết:

1. **Mặt nạ do người đưa:** SCSA (CVPR 2025) cấm attention giữa hai vùng khác nhãn; MAST (2026) phân bổ khối lượng attention theo mặt nạ người dùng.
2. **Tự tìm vùng:** StyleGallery (CVPR 2026) gom cụm đặc trưng diffusion rồi ghép cụm; ReStyle3D (SIGGRAPH 2025) dùng phân đoạn open-vocabulary; CoCoDiff (ICLR 2026) ghép từng pixel.
3. **Không dùng vùng:** Attention Distillation (CVPR 2025), SuRe (2025), StyleID++ (11/2026) dùng ràng buộc toàn cục hoặc theo token.

### 1.2 Điều cả ba nhánh bỏ qua

Nhánh 1 và 2 giả định **mỗi vùng ảnh đều có vùng tương ứng** bên tranh. Khi giả định sai:

| Phương pháp | Vùng không có cặp | Nguồn |
|---|---|---|
| SCSA | Attention chia đều 1/N (trung bình cả tranh); S-AdaIN chia 0/0 → NaN lan ra toàn ảnh | Code gốc, nhóm đã chạy lại công thức |
| MAST | Giữ nguyên nội dung | Sec. 3.3 |
| ASTAD, CACTI-F | Lùi về nội dung theo ngưỡng | Paper |
| ReStyle3D | Lùi **cứng** về attention toàn cục | Paper |
| StyleGallery | Không nói; mặt nạ xoá cứng trong loss; tác giả tự nhận "cụm sai thì ảnh tô vỡ từng phần" | Sec. 3.5, 5 |

Không có cơ chế nào biết **phép ghép chắc đến đâu**, và không có benchmark nào kiểm tra trường hợp này.

### 1.3 Vì sao đáng làm

- Đây là tình huống mặc định khi đem semantic style transfer ra dùng thật, không phải ngoại lệ.
- Hai nhánh đang đối đầu ("cần vùng" như SCSA, StyleGallery với "không cần vùng" như StyleID++, SuRe) chưa có cách so công bằng ở đúng chỗ mà vùng quan trọng. Benchmark của đề tài cung cấp cách so đó.

---

## 2. Câu hỏi nghiên cứu và giả thuyết

- **RQ1 (phân tích).** Các phương pháp hiện có hỏng thế nào khi mức lệch nhãn tăng từ 0 đến 75% diện tích ảnh, và khi mặt nạ bị nhiễu?
- **RQ2 (lùi về đâu).** Khi phép ghép không chắc, nên lùi về đâu: giữ nội dung, style toàn cục cứng, hay style toàn cục mềm theo độ tin cậy?
- **RQ3 (độ tin cậy).** Độ tin cậy ghép vùng giữa ảnh chụp và tranh có hiệu chỉnh được không (sai số hiệu chỉnh ECE thấp), kể cả trên tranh trừu tượng?
- **RQ4 (tổng quát).** Cùng một prior có cải thiện cả backbone feed-forward (SANet, StyTr2), attention diffusion (StyleID) lẫn loss chưng cất attention (StyleGallery) không?

**Giả thuyết chính (H).** Lùi mềm theo độ tin cậy đã hiệu chỉnh **không kém** bên tốt hơn giữa "mặt nạ cứng" và "không mặt nạ" khi nhãn khớp, và **thắng rõ** cả hai khi lệch nhãn hoặc mặt nạ nhiễu.

---

## 3. Đóng góp dự kiến

Viết sẵn bằng tiếng Anh để dùng lại trong paper:

1. **Analysis.** *We present the first systematic study of label mismatch in semantic style transfer, including a silent failure of SCSA (uniform attention and NaN statistics) when a content region has no counterpart in the style image.*
2. **Benchmark.** *We introduce a benchmark with controlled label mismatch (0–75%) and mask corruption, plus real photo–painting pairs annotated with region correspondences including an explicit "no-match" label, and metrics that score matched and unmatched regions separately.*
3. **Method.** *We propose a calibrated confidence prior that interpolates, per region, between region-restricted and global style attention. It recovers the hard-mask and mask-free extremes as special cases, plugs into feed-forward attention, diffusion attention and attention-distillation losses without training, and never produces empty attention rows.*
4. **Evaluation.** *Experiments on SANet, StyTr2, StyleID and StyleGallery show where hard masks, content fallback and mask-free methods fail, and where calibrated soft fallback helps.*

**Đóng góp nào chắc nhất:** C1 và C2 (chưa ai làm, không phụ thuộc kết quả phương pháp). C3 có độ mới vừa phải, vì dạng bias "log khối lượng theo vùng" đã có trong LAMA của MAST; cái mới là khối lượng lấy từ **độ tin cậy ghép tự động** và phần còn lại **lùi về style toàn cục**.

---

## 4. Định vị so với công trình gần nhất

| Công trình | Vùng | Độ tin cậy | Vùng không có cặp | Backbone | Khác đề tài ở đâu |
|---|---|---|---|---|---|
| SCSA (CVPR'25) | Người vẽ | Không | Hỏng âm thầm | CNN, Transformer, Diffusion | Đề tài sửa đúng lỗi này |
| MAST (arXiv'26) | Người vẽ, mặt nạ liên tục | Không | Giữ nội dung | SD 1.4 | Cùng dạng bias; khác nguồn khối lượng và nơi lùi về |
| StyleGallery (CVPR'26) | Tự động (cụm) | Không | Không nói | SD 1.5, tối ưu latent | Đề tài thay xoá cứng bằng mục tiêu có prior (Soft-SG) |
| ReStyle3D (SIGGRAPH'25) | Tự động (open-vocab) | Không | Lùi cứng về toàn cục | SD 1.5 | Mềm thay vì cứng; ghép theo embedding thay vì trùng tên |
| ASTAD (ECCV'26), CACTI-F (CVIU'25) | Có nhãn sẵn | Ngưỡng | Về nội dung | SD | Về style thay vì nội dung; độ tin cậy hiệu chỉnh |
| StyleID++ (arXiv'26) | Không | Không | Không áp dụng | SDXL, FLUX | Đối thủ "không cần vùng" |
| SuRe (arXiv'25), AD (CVPR'25) | Không | Không | Không áp dụng | SD 1.5 trở lên | Mốc "không cần vùng"; AD là đầu c = 0 của Soft-SG |

Chi tiết đối chiếu từng bài: `proposal/03-…`, `04-…`, `05-…`, `06-…`, `08-review-2026.md`.

---

## 5. Phương pháp

### 5.1 Ghép vùng và độ tin cậy

1. **Chia vùng:** SAM 2 tự động trên ảnh và tranh; gộp mảnh nhỏ hơn 1% diện tích.
2. **Đặc trưng vùng:** trung bình DINOv2, trung bình CLIP, và đặc trưng cấp thấp (màu Lab, độ sáng, vị trí, diện tích) để ghép theo **vai trò hình ảnh** (trời ↔ mảng nền sáng phía trên).
3. **Xác suất ghép:** $p(b\mid a) = \mathrm{softmax}_b(s_{ab}/T)$. Có thêm một lựa chọn "không có cặp" với điểm số học được.
4. **Độ tin cậy:** $c_a = \sigma(\beta(\max_b s_{ab} - \delta))$, hiệu chỉnh bằng hồi quy logistic hoặc temperature scaling. Hiệu chỉnh trên dữ liệu tổng hợp; **đo ECE trên cặp thật giữ riêng**.

### 5.2 Prior theo độ tin cậy

$$\tilde p(b\mid a) = c_a\,p(b\mid a) + (1 - c_a)\,\frac{|R_b|}{M},\qquad S'_{qk} = S_{qk} + \log\tilde p(b\mid a) - \log Z_b(q).$$

Chuẩn hoá theo $Z_b$ (như LAMA của MAST) để khối lượng attention trên vùng $b$ đúng bằng $\tilde p(b\mid a)$ với mọi logit. **Tính chất:** $c = 0$ cho attention toàn cục của backbone; $c = 1$ và ghép chắc cho attention giới hạn trong vùng như SCSA; $c < 1$ thì không bao giờ có hàng attention rỗng.

### 5.3 Ba cách cắm

| Nơi cắm | Backbone | Cách dùng prior | Đầu mút |
|---|---|---|---|
| Attention feed-forward | SANet, StyTr2 (qua SCSA) | Bias trong SSA; trọng số cho SCA; thống kê hỗn hợp cho S-AdaIN | UA ↔ SCSA |
| Attention diffusion, không tối ưu | StyleID (+ SCSA) | Bias trong self-attention của U-Net | StyleID ↔ StyleID + SCSA |
| Loss chưng cất attention | StyleGallery (**Soft-SG**) | Mục tiêu $\mathrm{softmax}(QK_s^\top + \log\pi_i)V_s$ thay cho mục tiêu xoá cứng | AD ↔ StyleGallery |

Paper đầu dùng hai dòng đầu (rẻ, chạy được trên Mac và Colab). Dòng thứ ba để cho bản tạp chí và luận văn.

---

## 6. Benchmark

### 6.1 Thành phần

| Phần | Cách tạo | Quy mô dự kiến | Nhãn |
|---|---|---|---|
| **A. Lệch nhãn có kiểm soát** | Từ các bộ có bản đồ tay (69 bộ của SCSA, thêm bộ dựng từ COCO-Stuff × WikiArt): cắt tranh hoặc che vùng để vùng biến mất | 4 mức lệch (0/25/50/75%) × khoảng 100 cặp | Tự động, biết chắc vùng nào mất cặp |
| **B. Nhiễu mặt nạ** | Từ bản đồ tay: lệch biên, đổi nhãn theo mảng, gộp vùng; với StyleGallery: làm hỏng cụm | 3 loại × 3 mức | Tự động |
| **C. Cặp thật** | Ảnh COCO × tranh WikiArt chọn tay để có lệch nhãn tự nhiên | Khoảng 150 cặp | SAM gợi ý vùng, người gán tương ứng vùng và nhãn "không có cặp"; 20% gán bởi 2 người để đo độ đồng thuận (Cohen κ) |

### 6.2 Kiểm soát yếu tố nhiễu

Đây là điểm reviewer chắc chắn hỏi (đã ghi trong `04-…`): benchmark phải đo **khả năng xử lý lệch nhãn**, không phải đo "SAM kém trên tranh". Vì vậy:
- Cân bằng diện tích vùng bị mất và tần suất lớp giữa các mức lệch.
- Báo cáo riêng theo trường phái tranh (hiện thực, ấn tượng, biểu hiện, trừu tượng).
- Có điều kiện **"mặt nạ đúng"** (dùng nhãn tay) bên cạnh "mặt nạ tự động", để tách lỗi phân đoạn khỏi lỗi ghép.

### 6.3 Thước đo

| Nhóm | Thước | Ghi chú |
|---|---|---|
| Vùng có cặp | SSL theo vùng; khoảng cách Gram/AdaIN theo cặp vùng | So đúng vùng tương ứng |
| Vùng không có cặp | Tỉ lệ hỏng (NaN, vùng một màu); giữ cấu trúc (LPIPS trong vùng); **hài hoà toàn cục** (khoảng cách thống kê với cả tranh) | Thước mới |
| Rò vật thể | Phát hiện vật thể của tranh xuất hiện trong ảnh kết quả (DINOv2/CLIP) | SuRe tự nhận còn thiếu thước này |
| Toàn ảnh | ArtFID, FID, CFSD, LPIPS | Thước chuẩn |
| Ghép vùng | Độ chính xác top-1, ECE của độ tin cậy | Trên phần C |
| Người xem | So cặp (2AFC), khoảng 30 người × 30 câu, khoảng tin cậy 95% | Một vòng cho paper đầu |

**Giấy phép:** không phân phối lại ảnh WikiArt; công bố ID, URL, mặt nạ và nhãn tương ứng.

---

## 7. Thực nghiệm

### 7.1 So sánh

**Trong cùng backbone (so công bằng nhất):** gốc không mặt nạ · SCSA + nhãn tay · SCSA + vùng tự động (cứng) · lùi cứng về toàn cục (kiểu ReStyle3D) · giữ nội dung (kiểu MAST/ASTAD) · **đề xuất**.

**Phương pháp ngoài (tham chiếu, trên tập con):** StyleGallery, AD, SuRe, CoCoDiff; MAST với mặt nạ tự động nếu có code; StyleID++ nếu đủ GPU.

### 7.2 Ablation

Chuẩn hoá prior ($|R_b|$ hay $Z_b$) · $c$ cố định hay hiệu chỉnh · có hay không lựa chọn "không có cặp" · DINOv2, CLIP hay thêm đặc trưng cấp thấp · nhiệt độ $T$ · SSA top-1 hay top-k.

### 7.3 Thống kê

Kiểm định Wilcoxon theo cặp ảnh; khoảng tin cậy bootstrap 95%; báo cáo theo từng mức lệch và từng trường phái. Siêu tham số chốt trên tập hiệu chỉnh trước khi chạy tập test.

### 7.4 Ngân sách tính toán (paper đầu)

| Việc | Nơi chạy | Ước lượng |
|---|---|---|
| SAM 2, DINOv2, CLIP trên khoảng 1.000 ảnh | Mac (MPS) hoặc Colab | Vài giờ |
| SANet, StyTr2: 2 backbone × 6 biến thể × khoảng 550 cặp | Mac | Dưới 2 giờ |
| StyleID: 6 biến thể × 550 cặp × khoảng 15 s | Colab A100 | Khoảng 14 giờ |
| Phương pháp ngoài: 4 × 200 cặp × khoảng 40 s | Colab | Khoảng 9 giờ |
| **Tổng** | | **Khoảng 25–30 giờ GPU** |

Bản tạp chí (Soft-SG): thêm khoảng 15–20 giờ GPU.

---

## 8. Kế hoạch 12 tháng

| Tháng | Việc | Mốc / đầu ra |
|---|---|---|
| **12/2026** | Chạy SCSA gốc trên ảnh thật lệch nhãn; tái hiện StyleID và SCSA trên Colab; thử nhanh 20 cặp: SAM 2 + DINOv2 → SANet + SCSA với cứng, giữ nội dung, mềm | Hình minh hoạ lỗi; số liệu thử |
| **1/2027** | **Cổng go/no-go:** mềm có thắng rõ trên 20 cặp không? Chốt thiết kế benchmark; viết công cụ gán nhãn (SAM gợi ý) | Quyết định hướng method hay benchmark-first |
| **2/2027** | Dựng phần A, B; gán nhãn phần C (khoảng 150 cặp, khoảng 15 giờ công) | Benchmark v1 |
| **3/2027** | Cài prior cho SANet, StyTr2, StyleID; hiệu chỉnh độ tin cậy; đo ECE | Code + bảng hiệu chỉnh |
| **4/2027** | Chạy toàn bộ so sánh, ablation; user study | Bảng kết quả đầy đủ |
| **5/2027** | Viết paper; **nộp BMVC 2027** (hạn dự kiến cuối tháng 5) | Bản nộp |
| **6–7/2027** | Song song: Soft-SG trên StyleGallery. Nếu BMVC chưa có kết quả hoặc có khả năng bị từ chối: chuẩn bị **WACV 2028 vòng 1** | Code Soft-SG |
| **8–9/2027** | Kết quả BMVC (thường khoảng 8/2027). Mở rộng: Soft-SG, benchmark lớn hơn, nhiều ảnh style | Bản tạp chí |
| **10/2027** | Nộp tạp chí (Computers & Graphics hoặc The Visual Computer) | Bản nộp tạp chí |
| **11–12/2027** | Viết luận văn, bảo vệ | Luận văn |

*Các hạn nộp là dự kiến theo năm trước; phải kiểm tra lại trang hội nghị khi có thông báo chính thức.*

**Phương án rẽ nhánh sau cổng tháng 1:**
- **Mềm thắng rõ:** giữ đủ bốn đóng góp.
- **Mềm chỉ ngang lùi cứng:** paper chuyển trọng tâm sang **benchmark + phân tích "lùi về đâu"**. Phương pháp thành một baseline có nguyên lý. Dạng paper này vẫn hợp với BMVC, WACV hoặc track dataset.
- **Không ghép được vùng trên tranh:** thu hẹp về tranh hiện thực và ấn tượng, báo cáo trừu tượng như giới hạn.

---

## 9. Cấu trúc luận văn

1. **Mở đầu:** bài toán, động lực, câu hỏi nghiên cứu, đóng góp.
2. **Cơ sở:** style transfer từ Gatys đến attention và diffusion; semantic style transfer; SCSA chi tiết.
3. **Phân tích lệch nhãn:** lỗi âm thầm của SCSA; phân loại cách các phương pháp hỏng (C1).
4. **Benchmark** (C2).
5. **Prior theo độ tin cậy:** ghép vùng, hiệu chỉnh, prior, ba cách cắm, các mệnh đề (C3).
6. **Thực nghiệm** trên feed-forward và StyleID (C4, paper đầu).
7. **Mở rộng sang StyleGallery** (Soft-SG, bản tạp chí).
8. **Kết luận và hướng mở.**

Chương 3, 4, 5, 6 lấy từ paper hội nghị; chương 7 từ bản tạp chí.

---

## 10. Phản biện dự đoán và cách trả lời

| Reviewer có thể nói | Trả lời |
|---|---|
| "Dạng bias này đã có ở MAST" | Đồng ý và cite. Đóng góp là khối lượng lấy từ độ tin cậy ghép tự động đã hiệu chỉnh, lùi về style thay vì nội dung, có thực nghiệm "lùi về đâu", cộng với benchmark và phân tích |
| "StyleGallery đã bỏ mặt nạ rồi" | StyleGallery vẫn xoá cứng và không biết khi nào ghép sai; thí nghiệm làm hỏng cụm cho thấy chỗ đó; Soft-SG sửa trực tiếp |
| "Sao không dùng phương pháp không cần vùng như StyleID++, SuRe?" | Benchmark đo đúng chỗ vùng quan trọng (style theo vùng, rò vật thể); có so trực tiếp |
| "Benchmark tổng hợp không thật" | Có phần C là cặp thật có nhãn tay và đo độ đồng thuận; kết quả báo cáo riêng hai phần |
| "SSL thiên vị phương pháp có vùng" | Báo cáo cả ArtFID, FID, CFSD, rò vật thể và người xem; SSL chỉ tính trên vùng có cặp |
| "Chỉ chạy SD 1.x" | Paper đầu tập trung feed-forward và SD 1.x vì tài nguyên; bản tạp chí thử thêm một backbone mới nếu đủ GPU |

---

## 11. Kế hoạch viết paper (BMVC: 9 trang nội dung, không tính tài liệu tham khảo)

| Trang | Nội dung | Hình / bảng |
|---|---|---|
| 1 | Mở đầu | **Hình 1 (teaser):** một cặp lệch nhãn, SCSA hỏng, MAST giữ nội dung, đề xuất lùi mềm |
| 2 | Công trình liên quan | Bảng định vị rút gọn |
| 3 | Phân tích lệch nhãn | Hình 2: hàng attention rỗng → chia đều / NaN |
| 4–5 | Phương pháp | Hình 3: pipeline; mệnh đề hai đầu mút |
| 5–6 | Benchmark | Hình 4: mẫu các mức lệch, mặt nạ nhiễu, cặp thật có nhãn |
| 6–8 | Thực nghiệm | Bảng chính theo mức lệch; đường suy giảm theo nhiễu; ablation; ảnh định tính |
| 9 | Kết luận, giới hạn | |

**Tóm tắt nháp (tiếng Anh):** *Semantic style transfer methods assume that every content region has a counterpart in the style image. Real photo–painting pairs rarely satisfy this. We show that existing methods either fail silently, freeze unmatched regions, or fall back to global style abruptly. We introduce a benchmark with controlled label mismatch, mask corruption and annotated real pairs, and a calibrated confidence prior that interpolates per region between region-restricted and global attention. The prior is training-free, recovers hard-mask and mask-free attention as special cases, and plugs into feed-forward, diffusion and attention-distillation stylizers.*

---

## 12. Rủi ro

| Rủi ro | Khả năng | Phương án |
|---|---|---|
| Bị làm trùng trong lúc thực hiện (lĩnh vực nóng: StyleID++, MotifFlow mới ra 11/2026) | Trung bình | Theo dõi arXiv hằng tuần (từ khoá: semantic style transfer, region correspondence, StyleGallery, SCSA); ưu tiên làm C1, C2 trước vì khó bị trùng hơn |
| Mềm không thắng | Trung bình | Phương án rẽ nhánh ở mục 8 |
| Gán nhãn tốn công hơn dự kiến | Trung bình | Giảm phần C xuống khoảng 100 cặp; dùng SAM gợi ý; ưu tiên chất lượng hơn số lượng |
| Thiếu GPU | Thấp–trung bình | Paper đầu chủ yếu chạy feed-forward trên Mac; diffusion chạy tập con |
| BMVC từ chối | Trung bình | WACV 2028; sửa theo nhận xét; bản tạp chí vẫn đi tiếp |
| Hạn nộp khác dự kiến | Thấp | Kiểm tra trang hội nghị từ 2/2027; ICIP 2027 là phương án paper ngắn |

---

## 13. Việc làm ngay trong 2 tuần tới

1. Gửi proposal này cho giảng viên hướng dẫn: chốt nơi nộp, phạm vi, yêu cầu luận văn (cần một paper được nhận hay chỉ cần nộp).
2. Theo dõi trang BMVC 2027, WACV 2028 và ICIP 2027 để có hạn chính thức.
3. Lập danh sách 20 cặp thử (lệch nhãn rõ) cho cổng tháng 1.
4. Đọc kỹ code StyleGallery, MAST (nếu có), StyleID++ để biết baseline nào chạy được trên Colab.

---

## Tài liệu tham khảo chính

1. Shang et al. *SCSA.* CVPR 2025. arXiv 2503.04119.
2. *MAST: Mask-Guided Attention Control for Training-Free Regional-Multi Style Transfer.* arXiv 2604.12281, 2026.
3. He et al. *StyleGallery.* CVPR 2026. arXiv 2603.10354.
4. *Attention Distillation.* CVPR 2025. arXiv 2502.20235.
5. *Transfer the Style, Not the Semantics (SuRe).* arXiv 2511.06365.
6. Xie, Kitahara. *StyleID++.* arXiv 2611.33323, 2026.
7. *ReStyle3D.* SIGGRAPH 2025. arXiv 2502.10377.
8. *ASTAD.* ECCV 2026. arXiv 2606.29286. · *CACTI-F.* CVIU 2025. arXiv 2505.16360.
9. *CoCoDiff.* ICLR 2026. arXiv 2602.14464. · *Semantix.* ICLR 2025. arXiv 2503.22344.
10. Chung et al. *StyleID.* CVPR 2024. · Park & Lee. *SANet.* CVPR 2019. · Deng et al. *StyTr2.* CVPR 2022.
11. Ravi et al. *SAM 2.* 2024. · Oquab et al. *DINOv2.* 2023. · Radford et al. *CLIP.* 2021.
12. *Semantic Segmentation in Art Paintings (DRAM).* CGF 2022. arXiv 2203.03238.
13. Wright, Ommer. *ArtFID.* GCPR 2022.
14. Hạn nộp tham khảo: [BMVC 2026 call for papers](https://bmvc2026.bmva.org/calls/call-for-papers/) · [WACV 2027 call for papers](https://wacv.thecvf.com/Conferences/2027/CallForPapers) · [ICIP 2027](https://2027.ieeeicip.org/).
