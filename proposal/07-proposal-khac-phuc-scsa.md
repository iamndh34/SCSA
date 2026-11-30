---
title: "Soft-SCSA: ghép vùng tự động theo độ tin cậy cho Semantic Style Transfer khi bản đồ nhãn không hoàn hảo, áp dụng cho SCSA và StyleGallery"
subtitle: "Đề xuất nghiên cứu (Research Proposal)"
date: "28/11/2026"
---

**Bài báo nền:** C. Shang, H. Wang, Z. Wang, X. Meng. *SCSA: A Plug-and-Play Semantic Continuous-Sparse Attention for Arbitrary Semantic Style Transfer.* CVPR 2025. [arXiv 2503.04119](https://arxiv.org/abs/2503.04119) · [code](https://github.com/scn-00/SCSA)

*Mọi con số gắn với đề tài này là mục tiêu hoặc minh hoạ, chưa phải kết quả đo.*

---

## Tóm tắt

SCSA (CVPR 2025) là một module cắm vào các mô hình style transfer có sẵn (SANet, StyTr2, StyleID) để mỗi vùng của ảnh lấy style từ đúng vùng tương ứng của tranh: trời lấy style trời, núi lấy style núi. Muốn vậy, người dùng phải cung cấp **hai bản đồ nhãn vẽ tay**, một cho ảnh và một cho tranh, và **nhãn hai bên phải khớp nhau**. SCSA dùng hai bản đồ này làm **mặt nạ cứng**: mọi cặp điểm khác nhãn bị cấm hoàn toàn.

Đề tài chỉ ra ba điểm yếu của SCSA có chung gốc là mặt nạ cứng đó. **(W1)** Phải có bản đồ vẽ tay. **(W2)** Khi ảnh có vùng mà tranh không có (lệch nhãn), SCSA hỏng âm thầm: đọc code gốc và chạy lại đúng công thức cho thấy S-AdaIN ra NaN lan ra toàn ảnh, còn attention biến thành phép lấy trung bình đều của cả tranh. **(W3)** Bản đồ chỉ cần sai một chút là vùng đó lấy style của vùng khác, vì mặt nạ cứng không biểu diễn được ý "ghép này không chắc".

Đề tài đề xuất **Soft-SCSA**:

- Tự chia vùng bằng SAM 2, rồi ghép vùng ảnh ↔ vùng tranh bằng đặc trưng DINOv2, CLIP và đặc trưng cấp thấp.
- Mỗi vùng ảnh có một **độ tin cậy** $c$ được hiệu chỉnh.
- Thay mặt nạ cứng bằng một **prior hỗn hợp** dùng chung cho attention và S-AdaIN.

Khi $c = 1$, phương pháp trở về đúng SCSA. Khi $c = 0$, nó trở về attention gốc của backbone. Ở giữa là nội suy liên tục. Vùng không có cặp vì thế tự lùi về style chung của cả tranh và không bao giờ ra NaN. Phương pháp vẫn training-free, vẫn cắm được vào nhiều backbone như SCSA. Dạng bias "log khối lượng theo vùng" đã có trong MAST (2026); cái mới của đề tài là khối lượng lấy từ độ tin cậy ghép vùng tự động, và phần không tin cậy lùi về style toàn cục thay vì giữ nội dung.

Đề tài còn **đem cùng độ tin cậy sang StyleGallery** (CVPR 2026), phương pháp tự chia vùng nhưng vẫn xoá cứng các vùng không liên quan trong loss style theo vùng. Thay mục tiêu cứng đó bằng mục tiêu attention có cùng prior, ta được **Soft-SG**: độ tin cậy bằng 0 thì trở về Attention Distillation (không vùng), bằng 1 thì trở về StyleGallery. Nhờ vậy cùng một module chạy được trên cả mạng feed-forward (SCSA) lẫn diffusion có tối ưu (StyleGallery).

Đánh giá dựa trên một **bộ test lệch nhãn và nhiễu bản đồ có kiểm soát**, dựng từ chính dữ liệu của SCSA. Bộ test đo riêng vùng có cặp và vùng không có cặp.

---

## 1. Bối cảnh và cơ sở lý thuyết

### 1.1 Từ Gatys đến attention-based style transfer

*Style transfer* tạo ảnh mới giữ **nội dung** của ảnh chụp (content) nhưng mang **phong cách** của một bức tranh (style). Gatys et al. (2016) tối ưu trực tiếp từng pixel theo ma trận Gram của đặc trưng VGG. Cách này đẹp nhưng chậm. AdaIN (Huang & Belongie, 2017) chỉ khớp trung bình và độ lệch chuẩn của đặc trưng nên chạy tức thì, nhưng style được áp **đồng đều cho cả ảnh**.

Nhóm phương pháp *attention-based arbitrary style transfer* (Attn-AST) cho mỗi điểm content tự chọn style. Ký hiệu $F_c$ là đặc trưng của ảnh, $F_s$ là đặc trưng của tranh:

$$Q = f_q(F_c),\quad K = f_k(F_s),\quad V = f_v(F_s),\qquad F_{cs} = \operatorname{softmax}\!\left(QK^\top\right)V .$$

Mỗi hàng của ma trận $QK^\top$ cho biết một điểm ảnh "giống" từng điểm tranh đến mức nào. Softmax biến hàng đó thành trọng số. Đầu ra là trung bình có trọng số của các value bên tranh. SANet (CVPR 2019) cài cơ chế này trên CNN, StyTr2 (CVPR 2022) trên Transformer, StyleID (CVPR 2024) trên self-attention của U-Net diffusion mà không cần train. SCSA gọi chung đây là **Universal Attention (UA)**.

### 1.2 Vấn đề khi ảnh và tranh cùng chủ đề

Khi ảnh và tranh cùng chủ đề, ví dụ ảnh phong cảnh và tranh phong cảnh, UA chỉ so **cấu trúc cục bộ**, không biết đâu là trời đâu là núi. Kết quả là một mảng vách đá có thể lấy màu của bầu trời trong tranh. Nhóm *semantic style transfer* giải bằng bản đồ nhãn hoặc tương ứng ngữ nghĩa: Neural Doodle (2016), Deep Image Analogy (SIGGRAPH 2017), STROTSS (CVPR 2019), MAST (ICCV 2021). Nhưng mỗi phương pháp là một mô hình riêng, không cắm được vào backbone có sẵn.

### 1.3 SCSA hoạt động thế nào

SCSA giữ nguyên backbone, chỉ thay khối UA bằng ba khối dùng chung một luật: **điểm thuộc nhãn $\ell$ chỉ được lấy style từ vùng nhãn $\ell$ bên tranh**. Luật được cài bằng một mặt nạ $\mathbb{1}[\ell(q) = \ell(k)]$: ô nào bằng 0 thì logit bị gán $-\infty$ trước softmax.

- **SCA (Semantic Continuous Attention).** Q, K lấy từ đặc trưng VGG của **ảnh bản đồ tô màu**, V lấy từ tranh. Trong một vùng, ảnh bản đồ gần như phẳng, nên mọi logit trong vùng cùng nhãn xấp xỉ bằng nhau. SCA vì thế gần bằng **trung bình V trên cả vùng tương ứng**, tức chuyển tông màu chung của vùng.
- **SSA (Semantic Sparse Attention).** Q, K lấy từ đặc trưng ảnh. Trong vùng cùng nhãn, chỉ giữ **một** key giống nhất (top-1), các key còn lại gán $-\infty$. Mỗi điểm chép nguyên value của điểm tranh giống nó nhất, nhờ đó giữ được nét cọ sắc.
- **S-AdaIN.** AdaIN tính riêng cho từng vùng: chuẩn hoá vùng $\ell$ của ảnh theo trung bình và độ lệch chuẩn của vùng $\ell$ bên tranh.

Đầu ra: $F_{cs} = \alpha_1 F_{SCA} + \alpha_2 F_{SSA} + F_{S\text{-}AdaIN}$.

### 1.4 Kết quả của SCSA

Trên 91 bộ dữ liệu tác giả tự tuyển (repo công bố 69 bộ), SCSA giảm SSL (*Semantic Style Loss*, lỗi style tính theo từng vùng) đáng kể trên cả ba backbone:

| Backbone | SSL gốc → +SCSA | FID gốc → +SCSA | CFSD gốc → +SCSA |
|---|---|---|---|
| SANet | 1,658 → **0,876** (−47%) | 14,34 → 13,08 | 0,110 → 0,087 |
| StyTr2 | 1,983 → **1,223** (−38%) | 12,53 → 12,40 | 0,075 → 0,071 |
| StyleID | 1,754 → **1,245** (−29%) | 12,59 → 12,45 | 0,092 → **0,118** (xấu đi) |

*Nguồn: Table 1 của paper SCSA, arXiv v1.*

Kết quả này chỉ đúng khi **bản đồ nhãn được vẽ cẩn thận và nhãn hai bên khớp nhau**. Đề tài đặt câu hỏi: chuyện gì xảy ra khi điều kiện đó không còn đúng?

---

## 2. Điểm yếu của SCSA và bằng chứng

### W1 · Phụ thuộc bản đồ nhãn vẽ tay, nhãn phải khớp

Tác giả tự nêu ở Appendix I: người dùng phải cung cấp bản đồ có nhãn khớp nhau. Trong repo, `sem.py` đọc ảnh bản đồ tô màu, rồi gán mỗi pixel vào màu gần nhất trong một **bảng màu cố định theo số thứ tự thư mục** (K-Means với tâm cố định). Không có pipeline cho ảnh mới, không có lớp "không xác định". Không có bản đồ thì SCSA không chạy được.

### W2 · Lệch nhãn làm SCSA hỏng âm thầm *(phát hiện của nhóm)*

Lệch nhãn là chuyện bình thường khi dùng ảnh thật. Ví dụ ảnh có **cây, núi, sông, trời** còn tranh chỉ có **cây và nhà**: núi, sông, trời không có vùng cùng nhãn bên tranh. Paper không nói gì về trường hợp này.

Nhóm đã đọc code gốc của tác giả (thư mục `SANet+SCSA/`, nhánh `main`). Các dòng liên quan:

```python
# SANet+SCSA/function.py — S-AdaIN, không kiểm tra s_number = 0
s_mean = (s_total / s_number).view(b, c, 1, 1)
# SANet+SCSA/SCSA.py — mặt nạ, dùng trong cả SCA và SSA
max_neg_value = -torch.finfo(S.dtype).max
S.masked_fill_(map<0.5, max_neg_value)
```

Sau đó nhóm chạy lại đúng các công thức này trên tensor giả:

| Khối | Điều xảy ra với vùng không có cặp | Kiểm tra |
|---|---|---|
| S-AdaIN | `s_number = 0` → $0/0$ = **NaN**. Kết quả được cộng dồn vào một tensor chung, và NaN × 0 vẫn là NaN, nên **NaN lan ra toàn bộ ảnh** | ✅ chạy lại công thức: NaN xuất hiện cả ngoài vùng |
| SCA | Cả hàng attention bằng cùng một giá trị $-3{,}4\times10^{38}$ → softmax **chia đều** $1/N$ → vùng đó nhận **trung bình cộng của toàn bộ tranh**, không phân biệt gì | ✅ ra đúng $1/N$ cho mọi ô |
| SSA | `argmax` trên hàng toàn giá trị bằng nhau, scatter lại vẫn là cùng giá trị → cũng chia đều, mất hẳn tính "sparse" | ✅ ra đúng $1/N$ |
| `sem.py` | Màu có ở ảnh mà không có ở tranh → mặt nạ tranh rỗng → rơi vào đường NaN ở trên | đọc code |

*Ghi chú: bản cài lại trong repo của nhóm (`scsa_nst.py`, dòng 403) bỏ qua vùng rỗng bằng `continue`, nên vùng đó bị xoá về 0 thay vì NaN. Cách này cũng sai, vì vùng mất toàn bộ cấu trúc nội dung. Hiện tượng chưa được chạy trên ảnh thật; đây là việc của tuần 1.*

**Ý nghĩa:** SCSA chỉ có hai trạng thái: "khớp nhãn → mặt nạ cứng" và "không khớp → hỏng". Không có trạng thái trung gian nào.

### W3 · Mặt nạ cứng giòn trước bản đồ sai

- Bản đồ được thu nhỏ kiểu nearest về 32×32 hoặc 64×64, nên biên vùng bị răng cưa. Một pixel nằm sai phía biên bị **cấm hoàn toàn** lấy style từ vùng đúng của nó.
- Nếu thay bản đồ tay bằng bản đồ tự động (có nhiễu), mỗi lỗi phân đoạn trở thành một lỗi style. Mặt nạ cứng không biểu diễn được ý "ghép này không chắc, đừng tin hoàn toàn".
- Phân đoạn trên tranh vốn kém. Mô hình train trên ảnh chụp chỉ đạt khoảng 34 mIoU trên bộ DRAM, và khoảng 15 mIoU với tranh Biểu hiện ([arXiv 2203.03238](https://arxiv.org/abs/2203.03238)). Vậy bản đồ tự động chắc chắn sẽ có lỗi.

### Các điểm yếu khác, không chọn làm trọng tâm

| Điểm yếu | Lý do chưa chọn |
|---|---|
| Tốn thời gian và bộ nhớ: vẫn tính ma trận N×N rồi mới cấm (tác giả tự nêu) | Chủ yếu là tối ưu cài đặt. Soft-SCSA giải được một phần như hệ quả phụ (mục 4.6) |
| SSA top-1 cứng có thể lặp texture | Đã có tiền lệ dùng nhiệt độ (StyleID, MAST 2026). Chạy như một ablation phụ |
| Đánh giá trên 91 bộ tự tuyển, metric SSL do tác giả tự đặt | Đề tài bổ sung metric độc lập (mục 5.3), nhưng không coi là đóng góp chính |
| CFSD xấu đi trên StyleID | Gắn với backbone diffusion, cần GPU mạnh. Để sau |

---

## 3. Mục tiêu và câu hỏi nghiên cứu

**Mục tiêu tổng quát:** làm cho SCSA dùng được với ảnh bất kỳ, không cần bản đồ vẽ tay, và không hỏng khi nhãn lệch hoặc bản đồ sai, trong khi vẫn giữ được chất lượng của SCSA khi điều kiện lý tưởng. Sau đó kiểm tra cùng cơ chế trên StyleGallery, đại diện cho nhánh diffusion tự chia vùng.

**Phạm vi:** một ảnh style cho mỗi ảnh content. StyleGallery cũng được chạy ở chế độ một ảnh style; trường hợp nhiều ảnh style để ở hướng mở rộng.

**Câu hỏi nghiên cứu:**

- **RQ1.** Thay bản đồ vẽ tay bằng ghép vùng tự động thì SCSA mất bao nhiêu chất lượng? Cơ chế mềm theo độ tin cậy lấy lại được bao nhiêu?
- **RQ2.** Khi mức lệch nhãn tăng dần, cách xử lý vùng không có cặp nào tốt nhất: để nguyên (SCSA gốc), lùi cứng về attention toàn cục, hay lùi mềm theo độ tin cậy?
- **RQ3.** Khi bản đồ bị nhiễu có kiểm soát, mặt nạ mềm có suy giảm chậm hơn mặt nạ cứng không?
- **RQ4.** Đem cùng độ tin cậy sang StyleGallery có làm nó bền hơn khi cụm sai hoặc lệch nhãn, mà không tụt trên benchmark chuẩn không?

**Giả thuyết:**

- **H1.** Ở dữ liệu nhãn khớp, Soft-SCSA với vùng tự động đạt SSL không kém SCSA dùng bản đồ tay quá 10%.
- **H2.** Ở dữ liệu lệch nhãn, Soft-SCSA không có lỗi số nào, và vùng không có cặp hài hoà với tranh hơn so với lùi cứng.
- **H3.** Độ dốc suy giảm theo mức nhiễu của Soft-SCSA nhỏ hơn của SCSA dùng mặt nạ cứng.
- **H4.** Trên benchmark chuẩn, Soft-SG không kém bên tốt hơn giữa Attention Distillation và StyleGallery; khi làm hỏng cụm có kiểm soát hoặc lệch nhãn, Soft-SG tụt chậm hơn StyleGallery.

---

## 4. Phương pháp đề xuất: Soft-SCSA

![Hình 1. Pipeline Soft-SCSA. Hai khối tô hồng là phần mới; backbone giữ nguyên, không train lại.](img/hinh1-pipeline.png)

### 4.1 Chia vùng tự động (giải W1)

- Chạy SAM 2 ở chế độ tự động trên ảnh và trên tranh. Gộp các mảnh nhỏ hơn khoảng 1% diện tích vào mảnh lân cận có đặc trưng DINOv2 gần nhất.
- Kết quả: ảnh có các vùng $a = 1..A$, tranh có các vùng $b = 1..B$. **Không cần đặt tên nhãn.** Phương pháp ghép thẳng vùng ↔ vùng, không qua chữ, nên tránh được câu hỏi "tranh trừu tượng thì CLIP gọi vùng này là gì".

### 4.2 Ghép vùng và độ tin cậy

Mỗi vùng được mô tả bằng ba nhóm đặc trưng: trung bình đặc trưng DINOv2 trong vùng (ngữ nghĩa hình ảnh), trung bình đặc trưng CLIP (ngữ nghĩa khái niệm), và đặc trưng cấp thấp (màu Lab trung bình, độ sáng, vị trí tâm, diện tích). Độ giống giữa vùng $a$ và vùng $b$:

$$s_{ab} = w_1 \cos\!\big(d_a, d_b\big) + w_2 \cos\!\big(e_a, e_b\big) + w_3\, g(a, b)$$

với $d$ là đặc trưng DINOv2, $e$ là đặc trưng CLIP, $g$ là độ giống cấp thấp. Đặc trưng cấp thấp giúp **ghép theo vai trò hình ảnh**: trời trong ảnh vẫn ghép được với "mảng nền sáng phía trên" của tranh, dù tranh không vẽ trời.

- **Xác suất ghép:** $p(b \mid a) = \operatorname{softmax}_b\big(s_{ab}/T\big)$, với $T$ là nhiệt độ.
- **Độ tin cậy:** $c_a = \sigma\big(\beta\,(\max_b s_{ab} - \delta)\big) \in (0, 1)$.

Hai tham số $\beta, \delta$ được **hiệu chỉnh** bằng hồi quy logistic trên 69 bộ có bản đồ tay của SCSA. Ở đó ta biết vùng nào ghép đúng, và (sau khi cắt tranh, mục 5.1) vùng nào không có cặp. Mục tiêu là $c_a$ xấp xỉ xác suất "vùng $a$ thực sự có cặp và cặp tốt nhất là đúng". Vì vùng "không có cặp" ở đây được tạo bằng cách cắt tranh, $c_a$ có thể học theo dấu vết của phép cắt. Do đó 40 cặp ảnh thật (mục 5.1) được **giữ riêng**, không dùng để hiệu chỉnh, chỉ dùng để kiểm tra độ hiệu chỉnh (sai số hiệu chỉnh ECE).

### 4.3 Prior hỗn hợp

Gọi $M$ là số điểm của tranh, $|R_b|$ là số điểm của vùng tranh $b$. Với query $q$ thuộc vùng ảnh $a$ và key $k$ thuộc vùng tranh $b$, định nghĩa:

$$\pi(k \mid q) = c_a \cdot \frac{p(b \mid a)}{|R_b|} + (1 - c_a)\cdot\frac{1}{M}.$$

Diễn giải: với xác suất $c_a$, điểm $q$ "tin" vào ghép vùng và trải đều sự chú ý trên vùng tranh được ghép. Với xác suất $1 - c_a$, nó trải đều trên cả tranh. Tổng khối lượng mà prior đặt lên vùng $b$ là

$$\tilde p(b \mid a) = \sum_{k \in R_b}\pi(k\mid q) = c_a\,p(b \mid a) + (1 - c_a)\,\frac{|R_b|}{M}.$$

Cả ba khối SCA, SSA, S-AdaIN đều dùng chung prior này.

**Biến thể chuẩn hoá chính xác.** Prior ở trên chỉ đặt đúng khối lượng $\tilde p(b\mid a)$ lên vùng $b$ khi các logit trong vùng bằng nhau (Mệnh đề 3). Cơ chế LAMA của MAST (2026) chuẩn hoá bằng hàm phân hoạch của từng vùng để khối lượng đạt đúng mục tiêu với mọi logit. Áp cùng cách đó:

$$S'_{qk} = S_{qk} + \log\tilde p(b \mid a) - \log Z_b(q),\qquad Z_b(q) = \sum_{k' \in R_b} e^{S_{qk'}} .$$

Dạng "cộng log khối lượng mục tiêu theo vùng" vì vậy **không phải đóng góp của đề tài**. Đóng góp nằm ở chỗ khối lượng $\tilde p$ lấy từ đâu (độ tin cậy ghép vùng tự động đã hiệu chỉnh) và phần còn lại đi về đâu (style toàn cục của tranh, không phải nội dung). Hai biến thể được so bằng ablation (mục 5.4).

### 4.4 Thay mặt nạ cứng trong ba khối

**SSA mềm.** Cộng log-prior vào logit thay cho bước gán $-\infty$, rồi vẫn lấy top-1:

$$S'_{qk} = (Q_2K_2^\top)_{qk} + \tau \log \pi(k \mid q),\qquad k^*(q) = \arg\max_k S'_{qk}.$$

Một key ở vùng khác chỉ thắng nếu nó giống $q$ hơn hẳn, đủ bù cho prior thấp.

**SCA mềm.** Trong SCSA, SCA gần bằng trung bình V trên vùng cùng nhãn (mục 1.3). Soft-SCSA không có ảnh bản đồ tô màu, nên đặt thẳng trọng số SCA bằng prior:

$$F_{SCA}(q) = \sum_k \pi(k \mid q)\, V_k = \sum_b \tilde p(b \mid a)\,\bar V_b,$$

với $\bar V_b$ là trung bình value trên vùng $b$. *Phương án thay thế để ablation:* tô một bản đồ màu theo ghép argmax, giữ Q/K của SCSA gốc rồi cộng thêm $\tau\log\pi$.

**S-AdaIN mềm.** Thay thống kê của "vùng cùng nhãn" bằng thống kê của hỗn hợp các vùng tranh với trọng số $\tilde p(b\mid a)$:

$$\tilde\mu_a = \sum_b \tilde p(b \mid a)\,\mu_b,\qquad \tilde\sigma_a^2 = \sum_b \tilde p(b \mid a)\big(\sigma_b^2 + \mu_b^2\big) - \tilde\mu_a^2 .$$

Đây là trung bình và phương sai đúng của một phân phối hỗn hợp. Không có phép chia nào có thể ra 0.

### 4.5 Tính chất

**Mệnh đề 1 (không suy biến).** Với mọi $c_a < 1$: $\pi(k\mid q) \ge (1 - c_a)/M > 0$ với mọi $k$. Do đó mọi logit $S'_{qk}$ hữu hạn, không có hàng attention nào bị cấm toàn bộ, và S-AdaIN mềm luôn xác định.

*Chứng minh:* hiển nhiên từ định nghĩa, vì số hạng thứ hai luôn dương.

**Mệnh đề 2 (hai đầu mút).**

- (a) Nếu $c_a = 0$: $\pi(k\mid q) = 1/M$ là hằng số theo $k$. Softmax không đổi khi cộng một hằng số vào cả hàng, nên SSA mềm trùng **UA top-1 của backbone**. SCA mềm cho trung bình V toàn tranh, và S-AdaIN mềm cho **AdaIN toàn ảnh**.
- (b) Nếu $c_a \to 1$ và $p(\cdot\mid a)$ dồn hết vào một vùng $b^*$: $\pi(k\mid q) \to 1/|R_{b^*}|$ với $k \in R_{b^*}$ và $\to 0$ với các key khác, nên $\log\pi \to -\infty$ ngoài $R_{b^*}$. Trong $R_{b^*}$, prior là hằng số. Vì vậy SSA mềm và S-AdaIN mềm trùng **SSA và S-AdaIN của SCSA với bản đồ "vùng $a$ ↔ vùng $b^*$"**. SCA mềm cho trung bình V trên $R_{b^*}$, tức **xấp xỉ** SCA gốc: SCA gốc lấy Q/K từ ảnh bản đồ tô màu nên trọng số trong vùng chỉ gần đều, không đều tuyệt đối.

*Chứng minh:* thế trực tiếp vào định nghĩa, dùng tính bất biến của softmax với phép cộng hằng số.

**Hệ quả.** SCSA (xấp xỉ ở khối SCA) và attention gốc là hai đầu của cùng một công thức. Độ tin cậy $c_a$ đặt mỗi vùng ở một điểm giữa hai đầu đó. Vùng không có cặp ($c_a$ nhỏ) tự lùi về style chung của tranh, không cần luật riêng.

**Mệnh đề 3 (khối lượng theo vùng).** (a) Với prior $\pi$ và $\tau = 1$: nếu các logit trong cùng một vùng tranh bằng nhau thì tổng trọng số attention trên vùng $b$ đúng bằng $\tilde p(b\mid a)$; nếu không, vùng có logit cao hơn vẫn nhận nhiều hơn. Chia cho $|R_b|$ chỉ ngăn vùng lớn "hút" attention vì có nhiều điểm. (b) Với biến thể chuẩn hoá theo $Z_b$, tổng trọng số trên vùng $b$ đúng bằng $\tilde p(b\mid a)$ **với mọi logit**.

*Chứng minh (b):* trọng số trên vùng $b$ là $\sum_{k\in R_b} e^{S_{qk}}\tilde p_b / Z_b$ chia cho tổng các vùng, tức $\tilde p_b / \sum_{b'}\tilde p_{b'} = \tilde p_b$.

### 4.6 Ví dụ số và hình minh hoạ

Ví dụ "ảnh cây–trời–núi–sông, tranh cây–nhà–nền sáng". *Số tự đặt để minh hoạ, không phải số đo:*

| Vùng ảnh | → cây | → nhà | → nền sáng | $c_a$ | Hành vi |
|---|---|---|---|---|---|
| cây | **0,92** | 0,05 | 0,03 | 0,95 | gần như SCSA: chỉ lấy từ cây |
| trời | 0,05 | 0,10 | **0,85** | 0,80 | ghép theo vai trò: lấy từ nền sáng |
| núi | 0,45 | 0,40 | 0,15 | 0,40 | không chắc: trộn cây và nhà, kéo một phần về toàn cục |
| sông | 0,30 | 0,25 | 0,45 | 0,15 | gần như attention gốc của backbone |

![Hình 2. Trọng số attention (minh hoạ) cho ba vùng ảnh. (a) SCSA gốc: trời và sông bị cấm cả hàng nên chia đều 1/N. (b) Lùi cứng: vùng không có nhãn khớp dùng attention toàn cục. (c) Soft-SCSA: trời được kéo về nền sáng nhờ ghép theo vai trò, sông với độ tin cậy thấp gần như dùng attention toàn cục.](img/hinh2-cung-vs-mem.png)

### 4.7 Thuật toán và chi phí

```text
Thuật toán Soft-SCSA (một lớp attention của backbone)
Vào : đặc trưng ảnh F_c, đặc trưng tranh F_s; vùng {R_a}, {R_b}; p(b|a), c_a
1. Với mỗi vùng tranh b: tính mean/std (mu_b, sigma_b) và trung bình value V̄_b
2. Với mỗi vùng ảnh a:
     p̃(b|a) = c_a·p(b|a) + (1−c_a)·|R_b|/M
     S-AdaIN mềm: chuẩn hoá F_c trên R_a theo (μ̃_a, σ̃_a) của hỗn hợp
     SCA mềm: F_SCA(q) = Σ_b p̃(b|a)·V̄_b,  với mọi q ∈ R_a
3. SSA mềm: S' = Q2·K2ᵀ + τ·log π ;  k*(q) = argmax_k S'[q,k] ;  F_SSA(q) = V[k*(q)]
4. Ra : F_cs = α1·F_SCA + α2·F_SSA + F_S-AdaIN
```

**Chi phí:**

- Ghép vùng chỉ trên vài chục vùng, nên không đáng kể. SAM 2 và DINOv2 chạy một lần cho mỗi ảnh, chỉ cần suy luận.
- SSA mềm có cùng độ phức tạp $O(NM)$ như SCSA, chỉ thêm một phép cộng bias.
- **Hệ quả phụ:** SCA mềm chỉ tốn $O(M + A\cdot B)$ thay vì $O(NM)$, vì trọng số có cấu trúc theo vùng. Đây là một phần lời giải cho điểm yếu chi phí mà tác giả tự nêu.

### 4.8 Siêu tham số

| Ký hiệu | Ý nghĩa | Cách chọn |
|---|---|---|
| $T$ | Nhiệt độ của $p(b\mid a)$ | Quét {0,02; 0,05; 0,1} trên tập hiệu chỉnh |
| $\beta, \delta$ | Hiệu chỉnh độ tin cậy | Hồi quy logistic trên 69 bộ |
| $\tau$ | Độ mạnh của prior trong SSA | Quét {0,5; 1; 2; 4} |
| $w_1, w_2, w_3$ | Trọng số đặc trưng | Mặc định (1; 0,5; 0,25), ablation riêng |
| $\alpha_1, \alpha_2$ | Trộn SCA/SSA | Giữ mặc định của SCSA cho từng backbone |

Mọi siêu tham số được chốt trên tập hiệu chỉnh **trước** khi chạy tập test, để tránh chỉnh theo kết quả.

### 4.9 Đem độ tin cậy sang StyleGallery (Soft-SG)

**StyleGallery làm gì.** StyleGallery (CVPR 2026) đảo ảnh về nhiễu bằng DDIM inversion, gom cụm đặc trưng U-Net bằng PCA + K-means, ghép cụm content với cụm style theo độ giống, rồi **tối ưu latent** 150 bước với hai loss trên 6 lớp self-attention cuối của U-Net Stable Diffusion 1.5:

$$\mathcal L_{RSL} = \sum_{i,j}\big\| \mathrm{Mask}\big(\mathrm{Attn}(Q_i, K_i, V_i)\big) - \mathrm{Attn}\big(\mathrm{Mask}(Q_i), K^s_j, V^s_j\big)\big\|_1,\qquad \mathcal L = \mathcal L_{RSL} + \lambda_c\,\|Q - Q_c\|_1 .$$

`Mask` **xoá cứng về 0** các điểm không thuộc cụm. Đây chính là loss của Attention Distillation (AD, CVPR 2025), chỉ thêm mặt nạ theo cụm; loss nội dung lấy nguyên từ AD.

**Ba lỗ hổng, đúng loại SCSA gặp.**

1. Không có độ tin cậy ghép: cụm ghép sai vẫn bị ép lấy style từ cụm sai. Tác giả tự nhận "cụm sai thì ảnh tô vỡ từng phần".
2. Không nói gì về cụm content không có cặp bên tranh.
3. Trên benchmark của SuRe (20 ảnh COCO × 40 tranh WikiArt, SD 1.5), StyleGallery đạt ArtFID 27,61, **thua chính AD không mặt nạ** (24,70). Trên benchmark của tác giả thì StyleGallery thắng AD (24,54 so với 26,21). Hai kết quả ngược nhau là dấu hiệu mặt nạ cứng lúc giúp, lúc hại, tuỳ dữ liệu.

**Soft-SG.** Giữ nguyên phần gom cụm và độ giống của StyleGallery. Từ độ giống $s_{ij}$ (Eq. 6 của họ) tính $p(j\mid i)$ và độ tin cậy $c_i$ như mục 4.2, rồi thay mục tiêu cứng bằng **mục tiêu attention có cùng prior** với Soft-SCSA:

$$\mathcal L_{\text{Soft-RSL}} = \sum_i \Big\| M_i \odot \Big(\mathrm{Attn}(Q, K, V) - \mathrm{softmax}\big(QK_s^\top/\sqrt d + \log \pi_i\big)V_s\Big)\Big\|_1 ,$$

với $\pi_i$ là prior của mục 4.3 (có thể dùng biến thể chuẩn hoá theo $Z_b$), $M_i$ là mặt nạ của cụm content $i$. Loss nội dung giữ nguyên.

**Hai đầu mút.**

- $c_i = 0$ với mọi cụm: prior là hằng số, mục tiêu là attention không mặt nạ, tức **đúng loss của AD**.
- $c_i = 1$ và ghép chắc chắn: mục tiêu chỉ còn cụm style được ghép, tức **loss của StyleGallery**.
- Ở giữa: cụm ghép chắc học style theo vùng, cụm không chắc hoặc không có cặp học style chung của cả tranh.

*Lưu ý:* hai đầu chỉ trùng khít khi các thiết lập khác (số bước inversion, số bước tối ưu, lớp attention, $\lambda_c$) giống nhau giữa AD và StyleGallery; việc này phải kiểm tra trong code trước khi viết claim.

**Mặt nạ cụm mềm (ablation).** Thay $M_i$ cứng bằng xác suất thuộc cụm, tính từ khoảng cách tới tâm K-means, để vùng nằm sát biên hai cụm không bị gán hẳn về một bên.

**Vì sao đáng làm.** Nó trả lời đúng câu reviewer sẽ hỏi: "StyleGallery đã bỏ được bản đồ nhãn rồi, cần gì nữa?". Câu trả lời là StyleGallery vẫn còn mặt nạ cứng và không biết khi nào ghép sai; cùng một cơ chế độ tin cậy sửa được cả SCSA lẫn StyleGallery. MAST (2026) đưa khối lượng theo vùng vào attention lúc sinh ảnh với mặt nạ người dùng; Soft-SG đưa nó vào **mục tiêu của loss chưng cất**, với cụm tự động và độ tin cậy.

---

## 5. Thiết kế thực nghiệm

### 5.1 Dữ liệu

| Bộ | Vai trò | Cách tạo |
|---|---|---|
| **69 bộ `sem_data` của SCSA** | Có bản đồ tay → giới hạn trên (oracle); hiệu chỉnh $c$; đo độ chính xác ghép vùng | Có sẵn |
| **Lệch nhãn có kiểm soát** | RQ2 | Từ 69 bộ: **cắt bớt tranh** để một hoặc vài vùng biến mất hẳn (ví dụ cắt hết phần trời). Nhờ vậy biết chính xác vùng ảnh nào mất cặp. Bốn mức: 0 / 25 / 50 / 75% diện tích ảnh không có cặp |
| **Nhiễu bản đồ có kiểm soát** | RQ3 | Từ bản đồ tay: co/giãn biên 2–8 pixel; đổi nhãn ngẫu nhiên 5–30% pixel; gộp hai vùng kề nhau |
| **Cặp thật lệch nhãn** | Kiểm tra ngoài điều kiện phòng thí nghiệm | Khoảng 40 cặp ảnh COCO × tranh WikiArt tự chọn, ảnh có vùng mà tranh không có. SAM tạo vùng, người duyệt và gắn nhãn "không có cặp". **Giữ riêng**, không dùng để hiệu chỉnh $c$ |

**Đo độ chính xác ghép vùng:** trên 69 bộ, mỗi vùng SAM được gán nhãn tay chiếm đa số diện tích của nó. Hai vùng SAM (ảnh, tranh) cùng nhãn tay được coi là một cặp đúng. Từ đó tính độ chính xác top-1 của $p(b\mid a)$ và đường hiệu chỉnh của $c_a$.

### 5.2 Phương pháp so sánh

Chạy trên SANet và StyTr2 (đã chạy được trên máy của nhóm). StyleID chạy thêm nếu đủ GPU (Colab).

| Ký hiệu | Mô tả | Vai trò |
|---|---|---|
| Base | Backbone gốc, không mặt nạ | Mức sàn |
| SCSA-oracle | SCSA + bản đồ tay | Giới hạn trên khi nhãn khớp |
| SCSA-auto | SCSA + vùng tự động, ghép argmax, mặt nạ cứng | Cho thấy W3 |
| SCSA-safe | SCSA + vùng không có cặp **lùi cứng** về attention toàn cục | Bản sửa tối thiểu, giống cách của ReStyle3D |
| SCSA-content | SCSA + phần không tin cậy **giữ nội dung** thay vì lùi về style | Cách lùi của MAST, ASTAD, CACTI-F |
| **Soft-SCSA** | Đề xuất | — |
| StyleGallery | Phương pháp không cần mặt nạ (CVPR 2026), chỉ trên diffusion | So định tính nếu chạy được |
| StyleID++ | Không dùng vùng: bias logit theo đồ thị self-attention của content (11/2026), SDXL/FLUX | Đối thủ "không cần vùng"; chạy trên tập con nếu đủ GPU |

### 5.3 Thước đo

| Khía cạnh | Thước | Ghi chú |
|---|---|---|
| Style đúng vùng | SSL, **chỉ tính trên vùng có cặp** | SSL không định nghĩa được cho vùng không có cặp |
| Vùng không có cặp | (1) tỉ lệ hỏng: NaN, vùng đen, vùng một màu; (2) giữ cấu trúc: LPIPS trong vùng; (3) hài hoà: khoảng cách thống kê VGG giữa vùng đó và **toàn bộ tranh** | Thước mới của đề tài |
| Chất lượng chung | ArtFID, FID, CFSD | Độc lập với SSL |
| Bền với nhiễu | Độ dốc của SSL và ArtFID theo mức nhiễu | RQ3 |
| Chi phí | Thời gian mỗi ảnh, bộ nhớ đỉnh | So với SCSA gốc |
| Chủ quan | User study: so cặp, khoảng 20 người × 20 câu | Báo cáo khoảng tin cậy 95% |

**Thống kê:** mọi so sánh giữa hai phương pháp dùng kiểm định Wilcoxon theo cặp ảnh. Báo cáo trung bình kèm khoảng tin cậy bootstrap 95%, không chỉ một con số.

### 5.4 Ablation

1. Mặt nạ cứng ↔ mềm; $c$ cố định (0,5) ↔ $c$ hiệu chỉnh.
2. Chuẩn hoá prior: không chuẩn hoá ↔ chia cho $|R_b|$ ↔ chuẩn hoá theo $Z_b$ kiểu LAMA (Mệnh đề 3).
3. Lùi về đâu: giữ nội dung (kiểu MAST, ASTAD) ↔ lùi cứng về toàn cục (kiểu ReStyle3D) ↔ lùi mềm về toàn cục theo $c$.
4. SCA mềm bằng prior ↔ SCA gốc trên bản đồ tô màu + bias.
5. DINOv2 ↔ CLIP ↔ có thêm đặc trưng cấp thấp.
6. Quét $\tau$ và $T$.
7. *(Phụ)* SSA top-1 ↔ top-k có nhiệt độ.

### 5.5 Tiêu chí thành công

1. Trên 69 bộ gốc (nhãn khớp): Soft-SCSA với vùng tự động **không kém SCSA-oracle quá 10%** về SSL (H1).
2. Trên tập lệch nhãn: **0% hỏng** (SCSA gốc hỏng ở mọi vùng không có cặp), và tốt hơn SCSA-safe lẫn SCSA-content có ý nghĩa thống kê ở thước hài hoà (H2).
3. Trên tập nhiễu: độ dốc suy giảm nhỏ hơn SCSA-auto (H3).

### 5.6 Thực nghiệm cho Soft-SG

| Mục | Thiết kế |
|---|---|
| Dữ liệu | (1) Benchmark chuẩn của SuRe (COCO × WikiArt), lấy tập con khoảng 200 cặp, để kiểm tra "không tụt". (2) Tập lệch nhãn ở mục 5.1. (3) **Làm hỏng cụm có kiểm soát**: gộp hai cụm, lệch biên cụm, đổi cụm được ghép, ở 3 mức; đánh thẳng vào hạn chế tác giả tự nhận |
| So sánh | AD (đầu $c = 0$), StyleGallery (đầu $c = 1$), StyleGallery + SAM (tuỳ chọn có sẵn của họ), SuRe (mạnh nhất trên benchmark chuẩn), StyleID++ nếu đủ GPU |
| Ablation | Mục tiêu cứng ↔ mềm; $c$ cố định ↔ hiệu chỉnh; mặt nạ cụm cứng ↔ mềm |
| Thước đo | Như mục 5.3; thêm độ suy giảm theo mức làm hỏng cụm |
| Tiêu chí thành công | H4: trên benchmark chuẩn không kém bên tốt hơn giữa AD và StyleGallery; khi làm hỏng cụm và khi lệch nhãn, tụt chậm hơn StyleGallery có ý nghĩa thống kê |
| Ngân sách GPU | StyleGallery khoảng 30 s/ảnh trên RTX 4090. Khoảng 1.500 lượt chạy × 40 s ≈ 15–20 giờ GPU trên Colab (A100 hoặc L4) |

---

## 6. Các công trình liên quan và điểm mới

### 6.1 Tổng quan

**Tự sinh vùng cho style transfer theo ngữ nghĩa.** *ReStyle3D* (SIGGRAPH 2025) tạo mặt nạ bằng phân đoạn open-vocabulary, ghép vùng theo **trùng tên lớp** bằng mặt nạ 0/1, và cho vùng không có cặp nhìn toàn bộ ảnh style. Bài này chỉ chạy trên Stable Diffusion, cho cảnh nội thất. *StyleGallery* (CVPR 2026) gom cụm đặc trưng U-Net sau DDIM inversion (PCA + K-means), ghép cụm theo tổng có trọng số của độ giống thống kê, DINOv2 và hình học, rồi tối ưu latent 150 bước. Mặt nạ cụm **xoá cứng về 0** các điểm không liên quan, và chỉ dùng bên trong loss style theo vùng chứ không đi vào attention lúc sinh ảnh; bài không có độ tin cậy ghép và không nói gì về cụm không có cặp. Tác giả tự nhận "cụm sai thì ảnh tô vỡ từng phần", và gọi tên SCSA là phương pháp phụ thuộc mặt nạ. *Semantix* (ICLR 2025) và *CoCoDiff* (ICLR 2026) ghép từng pixel bằng đặc trưng diffusion. Tất cả đều chỉ chạy trên diffusion.

**Độ tin cậy và phương án dự phòng.** *Style Mixer* (Pacific Graphics 2019) đã tính "độ tin cậy ghép", nhưng chỉ dùng để chọn cứng một style cho mỗi vùng. *CACTI-F* (CVIU 2025) dùng ngưỡng cứng theo cosine: dưới ngưỡng thì **giữ đặc trưng content**. *ASTAD* (ECCV 2026) dùng mặt nạ cứng theo nhãn kết hợp ngưỡng attention, rồi trộn mềm, nhưng cũng **lùi về content** và trộn theo khối lượng attention, không theo độ tin cậy ghép.

**Bias dạng log-prior trong attention.** *Indirect Attention* (2025) đã diễn giải bias attention như $\log p(j\mid i)$; đây cũng là dạng quen thuộc của relative position bias. Gần nhất với đề tài là *MAST* (arXiv 2604.12281, 2026): cơ chế LAMA cộng vào logit của mỗi vùng style một bias bằng log khối lượng mục tiêu, chuẩn hoá bằng hàm phân hoạch, và mặt nạ liên tục thì nội suy giữa các trường hợp. Nhưng mặt nạ của MAST do **người dùng** đưa, không có độ tin cậy ghép, vùng không được gán thì **giữ nội dung**, và chỉ chạy trên Stable Diffusion. Đề tài **không** claim dạng toán này; đề tài dùng nó với khối lượng lấy từ độ tin cậy ghép tự động và lùi về style toàn cục.

**Không dùng vùng.** *StyleID++* (arXiv 2611.33323, 11/2026) cộng bias vào logit theo các điểm lân cận trong self-attention của ảnh content, tuyên bố không cần mặt nạ hay bộ ghép vùng, và tự đặt mình đối lập với SCSA và StyleGallery. Đề tài dùng nó làm đối thủ để trả lời câu hỏi "có cần vùng không".

**Chống rò ngữ nghĩa không cần mặt nạ.** *SuRe* (arXiv 2511.06365) xáo trộn value của tranh để style không mang theo vật thể. Hướng này bổ sung chứ không thay thế được ghép vùng, vì nó không trả lời "vùng nào lấy style từ đâu".

### 6.2 Bảng định vị

| Ý tưởng | Đã có ở đâu | Đề tài có claim không |
|---|---|---|
| Tự sinh vùng hoặc mặt nạ | ReStyle3D, StyleGallery, ASTAD | ❌ Chỉ dùng như một bước |
| Vùng không có cặp lùi về style toàn cục | ReStyle3D (lùi **cứng**, chỉ diffusion) | ❌ Dùng làm baseline (SCSA-safe) |
| Lùi **mềm** khi ghép không chắc | CACTI-F, ASTAD: lùi về **content**, theo ngưỡng hoặc khối lượng attention | ⚠️ Khác: lùi về **style toàn cục**, theo **độ tin cậy ghép vùng đã hiệu chỉnh** |
| Bias dạng $\log$ prior; bias log khối lượng mục tiêu theo vùng, mặt nạ liên tục nội suy | Indirect Attention; **MAST/LAMA** (mặt nạ người dùng, vùng không gán giữ nội dung) | ❌ |
| Bias logit không cần vùng | StyleID++ | ❌ Dùng làm baseline |
| **Phát hiện lỗi âm thầm của SCSA khi lệch nhãn** | Chưa thấy ai nêu | ✅ |
| **Khối lượng theo vùng lấy từ độ tin cậy ghép tự động đã hiệu chỉnh; phần còn lại lùi về style toàn cục; dùng chung cho attention và S-AdaIN; trên backbone feed-forward** | Chưa thấy (gần nhất: MAST, nhưng mặt nạ người dùng và lùi về nội dung) | ✅ Đóng góp phương pháp chính (mức vừa phải) |
| **Độ tin cậy trong mục tiêu của loss chưng cất attention theo vùng (Soft-SG), nội suy giữa AD và StyleGallery** | Chưa thấy (StyleGallery: xoá cứng; MAST: trong forward, mặt nạ người dùng) | ✅ Đóng góp phương pháp thứ hai |
| **Bộ test lệch nhãn và nhiễu bản đồ có kiểm soát, đo riêng vùng không có cặp** | Chưa thấy | ✅ Đóng góp chắc chắn nhất |

---

## 7. Kế hoạch thực hiện (12 tuần)

| Tuần | Công việc | Đầu ra / mốc kiểm tra |
|---|---|---|
| 1–2 | Chạy SCSA gốc trên ảnh thật lệch nhãn để xác nhận W2 trên ảnh; cài SCSA-safe | Hình minh hoạ lỗi. **Mốc 1:** tái hiện được NaN / trung bình đều trên ảnh thật |
| 3–4 | Tạo tập lệch nhãn (cắt tranh) và tập nhiễu bản đồ từ 69 bộ; viết script đo | Bộ test v1 + script đo |
| 5–6 | Chia vùng SAM 2, đặc trưng vùng, ghép vùng; đo độ chính xác ghép; hiệu chỉnh $c$ | **Mốc 2:** bảng độ chính xác ghép + đường hiệu chỉnh |
| 7 | Cài Soft-SCSA vào SANet và StyTr2; kiểm tra Mệnh đề 2 bằng số ($c=0$ và $c=1$ phải khớp hai đầu) | **Mốc 3:** sai khác hai đầu mút ≈ 0 |
| 8 | Chạy so sánh và ablation cho Soft-SCSA; chọn và duyệt 40 cặp thật | Bảng kết quả phần SCSA |
| 9 | Tái hiện StyleGallery và AD trên Colab; đối chiếu thiết lập để hai đầu mút khớp | **Mốc 4:** tái hiện được số của StyleGallery trong sai số hợp lý |
| 10 | Cài Soft-SG (mục tiêu có prior, mặt nạ cụm mềm); tạo tập làm hỏng cụm | Code Soft-SG |
| 11 | Thực nghiệm Soft-SG (mục 5.6); user study nhỏ cho cả hai phần | Bảng kết quả phần StyleGallery |
| 12 | Viết báo cáo cuối kỳ, dọn code | Báo cáo + code + bộ test |

**Tài nguyên:** SANet và StyTr2 đã chạy được trên máy của nhóm (Mac, Apple Silicon). SAM 2, DINOv2, CLIP chỉ cần suy luận. StyleGallery, AD và StyleID cần GPU, dùng Colab (khoảng 15–20 giờ GPU cho phần StyleGallery).

**Sản phẩm bàn giao:**

1. Module Soft-SCSA cắm được vào SANet và StyTr2 (StyleID nếu kịp).
2. Soft-SG: bản sửa loss theo vùng của StyleGallery (code StyleGallery có license MIT).
3. Bộ test lệch nhãn, nhiễu bản đồ và làm hỏng cụm: script cắt tranh, script làm nhiễu, danh sách 40 cặp thật kèm nhãn "không có cặp".
4. Báo cáo kết quả, gồm phân tích lỗi W2 của SCSA gốc.

---

## 8. Rủi ro và phương án dự phòng

| Rủi ro | Khả năng | Phương án |
|---|---|---|
| Ghép vùng trên tranh trừu tượng sai nhiều | Cao | Báo cáo theo trường phái tranh. Đây cũng chính là lúc $c$ thấp phát huy tác dụng: ghép sai mà $c$ thấp thì vẫn an toàn |
| Soft-SCSA chỉ ngang SCSA-safe | Trung bình | Vẫn còn hai đóng góp: phát hiện W2 và bộ test. Phân tích khi nào mềm hơn cứng (theo mức lệch, theo mức nhiễu) |
| SAM 2 chia vùng quá vụn hoặc quá thô so với bản đồ tay | Trung bình | Thử nhiều mức gộp; dùng đặc trưng DINOv2 để gộp mảnh |
| Cắt tranh làm đổi bố cục, khiến tập lệch nhãn không tự nhiên | Trung bình | Bổ sung 40 cặp thật; báo cáo riêng hai tập |
| Độ tin cậy $c$ học theo dấu vết của phép cắt tranh | Trung bình | Kiểm tra độ hiệu chỉnh trên 40 cặp thật giữ riêng |
| Bị xem là "MAST + mặt nạ tự động" | Trung bình | Ablation "lùi về đâu" và so trực tiếp với SCSA-content; nhấn hai đóng góp không phụ thuộc công thức: lỗi W2 và bộ test |
| Không tái hiện được số của StyleGallery (công thức trong paper có chỗ không khớp văn bản) | Trung bình | Báo cáo số tự chạy làm mốc; so Soft-SG với StyleGallery trên cùng code của mình |
| Thiếu GPU cho phần StyleGallery | Trung bình | Phần Soft-SCSA độc lập và làm trước; Soft-SG chạy trên tập con nhỏ hơn hoặc dùng bản tăng tốc 28 bước của StyleGallery |
| Thêm tham số $\tau, T$ khó chọn | Thấp | Chốt trên tập hiệu chỉnh trước khi chạy test |
| Lĩnh vực đang nóng, có thể bị trùng ý tưởng | Trung bình | Theo dõi các bài cite SCSA và StyleGallery trên Google Scholar mỗi tháng |

---

## 9. Ý nghĩa và hướng mở rộng

**Ý nghĩa khoa học:** đề tài cho thấy mặt nạ cứng của SCSA chỉ là một đầu mút của một họ phương pháp liên tục, và đưa ra một cách có nguyên lý để chọn điểm trên họ đó cho từng vùng. Bộ test lệch nhãn lấp một khoảng trống trong đánh giá: hiện chưa có benchmark nào đo riêng vùng không có cặp.

**Ý nghĩa thực tiễn:** người dùng chỉ cần đưa ảnh và tranh như các phương pháp style transfer thông thường. Không phải vẽ bản đồ, không phải lo nhãn hai bên có khớp hay không.

**Hướng mở rộng:**

- **Chi phí:** tính SSA riêng cho các cặp vùng có $\tilde p$ đáng kể, thay cho ma trận N×N đầy đủ.
- **SSA mềm:** top-k có nhiệt độ để giảm lặp texture.
- **Nhiều ảnh style:** ghép vùng trên tập vùng của mọi ảnh style, như bối cảnh gallery của StyleGallery.
- **Kết hợp với SuRe:** xáo trộn value trong từng vùng đã ghép, để giữ phân phối style của vùng mà giảm rò vật thể. Đây là hướng paper tiếp theo nhóm đang khảo sát.

---

## Tài liệu tham khảo

1. C. Shang, H. Wang, Z. Wang, X. Meng. *SCSA: A Plug-and-Play Semantic Continuous-Sparse Attention for Arbitrary Semantic Style Transfer.* CVPR 2025. arXiv 2503.04119.
2. L. A. Gatys, A. S. Ecker, M. Bethge. *Image Style Transfer Using Convolutional Neural Networks.* CVPR 2016.
3. X. Huang, S. Belongie. *Arbitrary Style Transfer in Real-time with Adaptive Instance Normalization.* ICCV 2017.
4. D. Y. Park, K. H. Lee. *Arbitrary Style Transfer with Style-Attentional Networks (SANet).* CVPR 2019.
5. Y. Deng et al. *StyTr2: Image Style Transfer with Transformers.* CVPR 2022.
6. J. Chung, S. Hyun, J.-P. Heo. *Style Injection in Diffusion: A Training-free Approach for Adapting Large-scale Diffusion Models for Style Transfer (StyleID).* CVPR 2024. arXiv 2312.09008.
7. A. J. Champandard. *Semantic Style Transfer and Turning Two-Bit Doodles into Fine Artworks.* arXiv 1603.01768, 2016.
8. J. Liao et al. *Visual Attribute Transfer through Deep Image Analogy.* SIGGRAPH 2017.
9. N. Kolkin, J. Salavon, G. Shakhnarovich. *Style Transfer by Relaxed Optimal Transport and Self-Similarity (STROTSS).* CVPR 2019.
10. J. Huo et al. *Manifold Alignment for Semantically Aligned Style Transfer (MAST).* ICCV 2021.
11. *ReStyle3D: Scene-Level Appearance Transfer with Semantic Correspondences.* SIGGRAPH 2025. arXiv 2502.10377.
12. *StyleGallery.* CVPR 2026. arXiv 2603.10354.
13. *Semantix: An Energy-Guided Sampler for Semantic Style Transfer.* ICLR 2025. arXiv 2503.22344.
14. *CoCoDiff.* ICLR 2026. arXiv 2602.14464.
15. *Style Mixer: Semantic-aware Multi-Style Transfer Network.* Pacific Graphics 2019. arXiv 1910.13093.
16. *CACTI / CACTI-F.* CVIU 2025. arXiv 2505.16360.
17. *ASTAD.* ECCV 2026. arXiv 2606.29286.
18. *Indirect Attention.* arXiv 2509.26015, 2025.
19. *Transfer the Style, Not the Semantics (SuRe).* arXiv 2511.06365.
20. N. Ravi et al. *SAM 2: Segment Anything in Images and Videos.* 2024.
21. M. Oquab et al. *DINOv2: Learning Robust Visual Features without Supervision.* 2023.
22. A. Radford et al. *Learning Transferable Visual Models From Natural Language Supervision (CLIP).* ICML 2021.
23. *Semantic Segmentation in Art Paintings (DRAM).* Computer Graphics Forum 2022. arXiv 2203.03238.
24. M. Wright, B. Ommer. *ArtFID: Quantitative Evaluation of Neural Style Transfer.* GCPR 2022.
25. R. Zhang et al. *The Unreasonable Effectiveness of Deep Features as a Perceptual Metric (LPIPS).* CVPR 2018.
26. *MAST: Mask-Guided Attention Control for Training-Free Regional-Multi Style Transfer.* arXiv 2604.12281, 2026.
27. C. Xie, I. Kitahara. *StyleID++: Position-Decoupled and Structure-Coherent Style Retrieval across Diffusion Architectures.* arXiv 2611.33323, 2026.
28. *Attention Distillation: A Unified Approach to Visual Characteristics Transfer.* CVPR 2025. arXiv 2502.20235.
