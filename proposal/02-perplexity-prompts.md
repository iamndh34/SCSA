# Prompt tìm kiếm trùng lặp (dán vào Perplexity)

Viết bằng tiếng Anh để kết quả học thuật tốt hơn. Nên bật chế độ **Academic** hoặc **Pro/Deep Research**. Mỗi prompt kiểm tra một đóng góp riêng; dán lần lượt từng cái.

---

## Prompt 1 — Tổng quan: đã ai làm đúng ý tưởng này chưa
```
I am checking novelty for a research idea in neural style transfer. Find papers (2021–2026, including arXiv preprints) that do ANY of the following:

Idea: Replace the user-provided semantic label maps required by semantic style transfer methods (e.g., SCSA, CVPR 2025, arXiv 2503.04119) with AUTOMATIC region correspondence between a content PHOTO and a style PAINTING. Pipeline: segment both images (SAM / SAM 2), embed each region (CLIP or DINOv2), match regions across images (Hungarian matching or optimal transport, allowing many-to-one), then convert match confidence into a SOFT attention mask (log-probability bias instead of a hard 0/-inf mask), and handle content regions that have no semantic counterpart in the style image. The module should be plug-and-play for CNN, Transformer and diffusion-based style transfer, training-free.

For each relevant paper give: title, venue/year, arXiv link, which parts of the idea it already covers (automatic masks / region matching / soft confidence mask / unmatched regions / backbone-agnostic / training-free), and what it does NOT cover. Rank by overlap. Explicitly say if you find a paper that covers most of the idea.
```

## Prompt 2 — Ghép vùng tự động giữa ảnh chụp và tranh
```
Find papers on automatic semantic REGION correspondence or co-segmentation between a natural photograph and an artwork/painting (cross-domain: photo ↔ painting, sketch, cartoon), using SAM/SAM 2, CLIP, DINO/DINOv2 features, Hungarian matching or optimal transport. Include work in style transfer, image analogy, appearance transfer, or art analysis. Also report quantitative evidence of how well foundation models (SAM, CLIP, DINOv2, open-vocabulary segmenters like ODISE/NACLIP) segment or match regions in paintings vs photos, and any benchmark for this (e.g., DRAM dataset, "Semantic Segmentation in Art Paintings").
I already know: ReStyle3D (SIGGRAPH 2025, matches by identical class label, interior scenes), Style Mixer (PG 2019), Semantix (ICLR 2025), CoCoDiff (ICLR 2026), StyleGallery (CVPR 2026). Find OTHER papers. Years 2021–2026, include arXiv. For each: title, venue, arXiv link, matching mechanism, domain.
```

## Prompt 3 — Mask mềm theo độ tin cậy trong attention (QUAN TRỌNG NHẤT)
```
I need to know whether this mechanism already exists: an attention bias M_ij = τ · log p(j | i), where p(j | i) is the probability/confidence that content region i corresponds to style region j, added to attention logits. When the match is certain it becomes a hard semantic mask (like SCSA, CVPR 2025); when the match is uncertain it degrades to ordinary global attention. So it continuously interpolates between region-restricted attention and global attention, per region.

Search for papers (2019–2026, include arXiv) that use a SOFT, probability- or confidence-weighted attention mask/bias instead of a hard 0/-inf mask, in: style transfer, appearance transfer, image editing, diffusion attention control (prompt-to-prompt, regional prompting, layout-to-image), video correspondence, or segmentation-guided attention. Also check: "log-prior attention bias", "uncertainty-aware attention", "soft attention masking", "attention with segmentation prior", "probabilistic correspondence attention".
Already known (do not just repeat): ReStyle3D (binary class mask), Style Mixer (confidence used only for hard style selection), SCSA (hard mask).
For each paper: title, venue, link, the EXACT formula/mechanism, and whether the soft weight comes from match confidence. Say clearly if any paper already does essentially this.
```

## Prompt 4 — Vùng không có cặp (lệch nhãn)
```
In semantic/region-based style transfer or appearance transfer, find papers that explicitly handle content regions with NO semantic counterpart in the style image (mismatched label sets, e.g., content has sky, river, mountain; style painting has only trees and a house). How do they handle it: fallback to global style/attention, nearest semantic class, matching by visual role (brightness, texture, position), partial/unbalanced optimal transport, user input?
Also find any EVALUATION protocol or benchmark that measures performance as the degree of label mismatch between content and style increases, or that evaluates unmatched regions separately.
Already known: ReStyle3D (unmatched regions attend to the whole style image), Semantix (falls back to color/position when correspondence is weak). Find others. Years 2017–2026, include arXiv.
```

## Prompt 5 — Đối chiếu các bài gần nhất đã biết
```
Compare these papers on: (1) how they obtain semantic correspondence between content and style images, (2) hard vs soft masking in attention, (3) handling of unmatched regions, (4) whether they work without user masks, (5) whether they work outside diffusion models (CNN/Transformer style transfer).
- SCSA (CVPR 2025, arXiv 2503.04119)
- ReStyle3D (SIGGRAPH 2025, arXiv 2502.10377)
- StyleGallery (CVPR 2026, arXiv 2603.10354)
- MAST: Mask-Guided Attention Control for Training-Free Regional-Multi Style Transfer (arXiv 2604.12281)
- CoCoDiff (ICLR 2026, arXiv 2602.14464)
- Semantix (ICLR 2025, arXiv 2503.22344)
- LDM-styler (J. King Saud Univ. CIS, 2026)
- MAST: Manifold Alignment for Semantically Aligned Style Transfer (ICCV 2021)
- Splice (CVPR 2022)
Present as a table. Quote the method section for each claim. Then list any 2025–2026 paper that cites SCSA or ReStyle3D and generates semantic masks automatically.
```

## Prompt 6 — Đóng vai reviewer
```
Act as a strict CVPR/ICCV reviewer. A paper proposes, as a training-free plug-in replacing user masks in SCSA (CVPR 2025):
(a) automatic SAM 2 + DINOv2/CLIP region matching between a content photo and a style painting via optimal transport (many-to-one),
(b) converting match confidence into a soft attention bias τ·log p(j|i) that interpolates between SCSA's hard semantic mask and global attention,
(c) a benchmark with increasing label mismatch between content and style.
Relevant prior work: ReStyle3D (SIGGRAPH 2025: ODISE masks, same-class binary mask, unmatched regions attend globally), Style Mixer (PG 2019: correspondence confidence for hard style selection), Semantix, CoCoDiff, StyleGallery.
Write the review: summary, strengths, weaknesses, the strongest novelty objection, and exactly which experiments/results would change your score from reject to accept. Be harsh and specific.
```

---

**Mẹo:** khi Perplexity đưa ra một paper, hãy hỏi thêm một câu: *"Open the paper and quote the method section that does X"*. Nó hay bịa hoặc gán sai cơ chế cho paper, nên cần bắt nó trích nguyên văn để kiểm chứng. Kết quả nên dán lại vào `proposal/` để tổng hợp.
