# Kiểm tra "Cited by" của SCSA — có ai đã làm trùng hướng chưa?

*Ngày kiểm tra: 07/11/2026*

**Mục đích:** việc số 1 trong "Ba việc đầu tiên" (xem `00-hoi-thoai-dinh-huong.md`, mục 6). Cần biết đã có paper nào **tự động tạo hoặc ghép mask vùng ngữ nghĩa** để thay map vẽ tay của SCSA chưa, có **mask mềm theo độ tin cậy** chưa, và có **xử lý vùng không có cặp** chưa.

**Nguồn:** OpenAlex (SCSA = `W4413145295`, `cited_by_count = 15`), cộng thêm tìm kiếm web. Semantic Scholar bị rate-limit (HTTP 429), còn Google Scholar chưa kiểm tra được bằng công cụ. → **Bạn nên tự mở Google Scholar "Cited by" để đối chiếu**, vì Scholar thường đủ hơn OpenAlex với preprint năm 2026.

---

## Kết luận nhanh

**Chưa thấy paper nào làm trùng hướng đã chốt** (SAM/DINO ghép vùng tự động + mask mềm theo độ tin cậy + vùng không có cặp, cắm vào SCSA).

- Phần lớn paper cite SCSA chỉ nhắc nó như một baseline hoặc một module attention. Một số trong danh sách thậm chí chỉ trùng tên viết tắt "SCSA" (ví dụ spatial-channel attention).
- **Đối thủ gần nhất là CoCoDiff (ICLR 2026):** tự động tạo correspondence dày đặc, không cần nhãn, nhưng **chỉ chạy trên diffusion**, ghép theo từng pixel chứ không theo vùng, và không có cơ chế cho vùng không có cặp. Paper này cần được thêm vào danh sách baseline.

## Các paper style transfer có cite SCSA

| Paper | Nơi đăng | Cách làm | Có trùng không? |
|---|---|---|---|
| **CoCoDiff** — Correspondence-Consistent Diffusion ([arXiv 2602.14464](https://arxiv.org/abs/2602.14464)) | ICLR 2026 | Training-free trên LDM. Module correspondence từng pixel tạo alignment map dày đặc giữa content và style, thêm cycle-consistency để giữ hình học. | **Gần nhất.** Ghép tự động, nhưng chỉ cho diffusion, theo pixel thay vì theo vùng, không có độ tin cậy hay xử lý vùng không có cặp. → **Thêm vào baseline.** |
| **SSDAF-Net** — Sparse and dense semantic adaptive attention ([Springer](https://link.springer.com/article/10.1007/s00530-026-02383-x)) | Multimedia Systems 32:321, 06/2026 | Hai nhánh attention sparse và dense để xử lý vùng content–style tương quan yếu; có thêm module "làm sạch" content. Mạng có train. | Ý "vùng tương quan yếu" hơi gần phần vùng không có cặp, nhưng **không có mask hay ghép vùng tường minh**. Nên đọc full text để trích dẫn. |
| **CASPNet** — Cross-level semantic alignment & structure preservation | Multimedia Systems 32:551, 08/2026 (code: zkzhu02/CASPNet) | Channel attention lọc style, căn chỉnh local/global, structure-aware gate. Mạng có train. | Không trùng: "alignment" ở đây là căn chỉnh feature, không phải ghép vùng. |
| **LDM-styler** — Semantic-aware oil painting style transfer ([Springer](https://link.springer.com/article/10.1007/s44443-026-00978-y)) | JKSU-CIS 2026 | Latent diffusion, chạy k-means trên feature DINOv2 để tạo vùng ngữ nghĩa. Có hàm mục tiêu train. | **Cần đọc kỹ:** dùng DINOv2 + clustering giống bước 2 của mình, nhưng chỉ cho tranh sơn dầu, chỉ trên diffusion, và có train. |
| **COTA** — Color-guided optimal transport attention | Array 2026 | Prior tương ứng màu bằng optimal transport đưa vào attention. | Chỉ dùng OT cho màu, không cho vùng ngữ nghĩa. Cần trích dẫn nếu mình dùng OT để ghép. |
| RECDFS | JKSU-CIS 2026 | Rotation-equivariant conv + delayed feature statistics. | Không liên quan. |
| Three Goals, One Go | IEEE TCSVT 2026 | Gộp color transfer, style transfer và enhancement trong một mô hình. | Không liên quan. |
| UniCSG ([arXiv 2604.17850](https://arxiv.org/abs/2604.17850)) | LNCS 2026 | Style-driven generation, tách semantic và frequency. | Không liên quan trực tiếp. |

**Không phải style transfer (bỏ qua):** DFSMamba (super-resolution ảnh viễn thám, có dùng SCSA thật), PolaFormer++, Representative Spectral Correlation Network, FI-MambaNet, HFGAD, và hai bài YOLOv11 ("SCSA" ở đây là module khác, trùng tên).

## Paper liên quan không nằm trong danh sách cite của OpenAlex

- **StyleGallery** (CVPR 2026, [arXiv 2603.10354](https://arxiv.org/abs/2603.10354)): có nhắc đến SCSA trong bài, nhưng OpenAlex chưa ghi nhận. Đây là dấu hiệu OpenAlex thiếu dữ liệu, càng cần kiểm tra lại trên Scholar.
- **MAST 2026** ([arXiv 2604.12281](https://arxiv.org/abs/2604.12281)): không cite SCSA, nhưng tự ghi hạn chế là cần mask do người dùng cung cấp.
- **Eye-for-an-eye** (WACV 2026): appearance transfer training-free dùng correspondence ngữ nghĩa dày đặc (SD-DINO) trên diffusion. Không phải style transfer từ tranh, nhưng nên cite trong phần related work về correspondence.

## Ảnh hưởng tới proposal

1. **Baseline cập nhật:** SCSA + map vẽ tay (giới hạn trên), SCSA + NACLIP, StyleGallery, MAST 2026, **CoCoDiff (mới thêm)**.
2. **Phân biệt với CoCoDiff:** paper của mình (a) ghép **theo vùng** và cắm được vào CNN/Transformer/Diffusion, (b) có **độ tin cậy → mask mềm**, (c) xử lý **vùng không có cặp** và đo trên tập có độ lệch nhãn tăng dần.
3. **Phân biệt với LDM-styler:** bài đó cũng clustering trên DINOv2, nên cần nhấn mạnh rằng phần đóng góp của mình **không phải ở bước chia vùng** mà ở bước ghép vùng có độ tin cậy, mask mềm, và việc cắm được vào nhiều kiến trúc.
4. **Việc còn lại:** đọc full text SSDAF-Net và LDM-styler; mở Google Scholar "Cited by" của SCSA để bổ sung các preprint OpenAlex còn thiếu.
