"""Chặng 5, phần proposal (bản 6, 2026-11-28): lỗi âm thầm khi lệch nhãn → Soft-SCSA → kiểm chứng.
Nguồn: proposal/07-proposal-khac-phuc-scsa.md. Số trên thanh độ tin cậy và mức lệch là minh hoạ."""
from lib import *

S = []
LS = DATA["labelsS"]

def part_print(id_, src, x, y, w, h, pos, mat=12):
    """A print showing only part of an image (top or bottom band), same scale as a w x w print."""
    return (f'<div id="{id_}" class="print" style="left:{x}px;top:{y}px;width:{w + 2*mat}px;height:{h + 2*mat}px;padding:{mat}px">'
            f'<img src="{src}" alt="" style="width:{w}px;height:{h}px;object-fit:cover;object-position:{pos};display:block"></div>')

# ---------------- pfail: tranh không có trời → SCSA hỏng âm thầm ----------------
sid = "pfail"
W, CUT = 300, 81                       # 27% phía trên của tranh mẫu 29 là trời
m = title(sid, "Tranh không có trời: SCSA hỏng âm thầm", ("hỏng",))
m += print_img("pf-c", IMG + "29.jpg", 192, 250, W)
m += label("pf-cl", "ảnh: trời · vách núi · rừng · dãy xa", 192, 600, 360, 30, INK, weight=600)
m += print_img("pf-s", IMG + "29_paint.jpg", 600, 250, W)
m += part_print("pf-sb", IMG + "29_paint.jpg", 600, 250 + CUT, W, W - CUT, "50% 100%")
m += part_print("pf-st", IMG + "29_paint.jpg", 600, 250, W, CUT, "50% 0%")
m += label("pf-sl", f'tranh cắt bỏ phần trời: {acc("không còn")} vùng “trời”', 600, 600, 340, 30, INK, weight=600)
QI, QC = 2, 25                         # một điểm trời trên ảnh: hàng 0, cột 2 của lưới 12 x 12
qx, qy = 192 + 12 + QI * QC, 250 + 12
ROW = [i for i in range(G * G) if LS[i] != 0][::9][:10]
TS, TG, TX, TY = 56, 6, 1100, 320
row = ""
for j, k in enumerate(ROW):
    r, c = divmod(k, G)
    row += (f'<div class="pf-t tile" style="left:{TX + j*(TS+TG)}px;top:{TY}px;width:{TS}px;height:{TS}px;background-image:url({IMG}29_paint.jpg);'
            f'background-size:{G*TS}px {G*TS}px;background-position:-{c*TS}px -{r*TS}px"></div>')
m += row
m += (f'<div id="pf-q" class="tile" style="left:1000px;top:{TY}px;width:{TS}px;height:{TS}px;background-image:url({IMG}29.jpg);'
      f'background-size:{G*TS}px {G*TS}px;background-position:-{QI*TS}px 0px;outline:4px solid {ACC}"></div>')
m += label("pf-ql", "điểm trời của ảnh → điểm của tranh đã cắt", 1000, 262, 728, 30, INK2, weight=500)
ov = hatch_def("pf-hatch")
ov += f'<rect id="pf-qbox" x="{qx}" y="{qy}" width="{QC}" height="{QC}" fill="none" stroke="{ACC}" stroke-width="4"/>'
ov += f'<path id="pf-ar" d="M1064 {TY+28} L1090 {TY+28}" stroke="{INK}" stroke-width="4" fill="none"/>'
ov += f'<path id="pf-cut" d="M596 {250+12+CUT} L928 {250+12+CUT}" stroke="{ACC}" stroke-width="4" stroke-dasharray="14 10" fill="none"/>'
ov += "".join(f'<rect class="pf-h" x="{TX + j*(TS+TG)}" y="{TY}" width="{TS}" height="{TS}" fill="url(#pf-hatch)"/>' for j in range(len(ROW)))
ov += "".join(f'<rect class="pf-b" x="{TX + j*(TS+TG) + 8}" y="500" width="{TS-16}" height="64" fill="{INK}" fill-opacity="0.55"/>' for j in range(len(ROW)))
m += svg(ov)
m += label("pf-hl", "nhãn “trời” không có bên tranh → cả hàng bị cấm (−∞)", 1000, 396, 728, 32, INK, weight=600)
m += label("pf-bl", "softmax chia đều, mỗi ô 1/N: SCA và SSA ra trung bình cả tranh", 1000, 584, 728, 32, INK, weight=600)
m += eq("pf-nan", f'S-AdaIN: μ = Σ / 0 = {acc("NaN")}', 712, "NaN × 0 vẫn là NaN → lan ra toàn ảnh", left=1000, width=728, size=44)
m += line("pf-src", "Đọc code gốc (SANet+SCSA) và chạy lại đúng các công thức đó; chưa chạy trên ảnh thật.", 900, 30, weight=500, color=INK2)
js = [WORDS(f"{sid}-tw", 0.1), PLACE("#pf-c", 0.3), PLACE("#pf-s", 0.45), FADE("#pf-cl", 0.7),
      HIDE("#pf-sb"), HIDE("#pf-st"), HIDE("#pf-cut"), HIDE("#pf-qbox"),
      FADE("#pf-cut", 1.3, 0.25),
      'tl.set("#pf-sb",{opacity:1},1.6);', 'tl.set("#pf-st",{opacity:1},1.6);', 'tl.set("#pf-s",{opacity:0},1.6);',
      'tl.fromTo("#pf-st",{y:0,rotation:0},{y:-70,rotation:-4,duration:0.7,ease:"power2.inOut"},1.6);',
      FADE("#pf-st", 1.9, 0.4, 1, 0), FADE("#pf-cut", 2.0, 0.3, 1, 0), BLUR("#pf-sl", 2.1),
      FADE("#pf-qbox", 2.6, 0.2), FADE("#pf-ql", 2.6), PLACE("#pf-q", 2.7, 0.5), FADE("#pf-ar", 2.9, 0.2),
      'tl.fromTo(".pf-t",{opacity:0},{opacity:1,duration:0.3,stagger:0.03},2.9);',
      'tl.fromTo(".pf-h",{opacity:0},{opacity:1,duration:0.25,stagger:0.03},3.3);', BLUR("#pf-hl", 3.6),
      'tl.fromTo(".pf-b",{scaleY:0,transformOrigin:"50% 100%"},{scaleY:1,duration:0.5,ease:"expo.out",stagger:0.02},4.4);', BLUR("#pf-bl", 4.8),
      BLUR("#pf-nan", 5.6), FADE("#pf-nan-n", 5.8), FADE("#pf-src", 6.0)]
S.append(dict(id=sid, label="Lỗi khi lệch nhãn", dur=6.8, frags=[1.0, 2.5, 4.1, 5.3, 6.4], html=m, js="\n".join(js), title="Tranh không có trời: SCSA hỏng âm thầm",
  notes="(xem notes.py)"))

# ---------------- psoft: mặt nạ mềm theo độ tin cậy ----------------
sid = "psoft"
m = title(sid, "Đề xuất: mặt nạ mềm theo độ tin cậy", ("mềm",))
FLOW = [("SAM 2 tự chia vùng", "cả ảnh và tranh, không vẽ tay"),
        ("Ghép vùng ↔ vùng", "DINOv2 + CLIP + màu, vị trí"),
        ("Độ tin cậy c", "hiệu chỉnh trên 69 bộ")]
ar = ""
for j, (h, d) in enumerate(FLOW):
    x = 192 + j * 528
    m += label(f"ps-f{j}", h, x, 240, 460, 40, INK, weight=800)
    m += label(f"ps-fd{j}", d, x, 294, 460, 30, INK2, weight=500)
    if j < 2:
        ar += f'<path id="ps-a{j}" d="M{x+430} 266 L{x+500} 266" stroke="{INK}" stroke-width="4" fill="none"/><path id="ps-ah{j}" d="M{x+488} 254 L{x+508} 266 L{x+488} 278Z" fill="{INK}"/>'
PI = (f'π(k | q) = c · p(b | a) / |{v("R", "b")}| + (1 − c) / M')
m += eq("ps-eq", PI, 410, "cộng τ·log π vào attention thay cho gán −∞; S-AdaIN dùng cùng trọng số", size=52, note_gap=84)
BX0, BX1, BY = 300, 1620, 720
ar += f'<path id="ps-bar" d="M{BX0} {BY} L{BX1} {BY}" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
ar += f'<path id="ps-t0" d="M{BX0} {BY-22} L{BX0} {BY+22}" stroke="{INK}" stroke-width="6"/><path id="ps-t1" d="M{BX1} {BY-22} L{BX1} {BY+22}" stroke="{INK}" stroke-width="6"/>'
DOTS = [("trời", 0.10, 0, "up"), ("dãy xa", 0.55, 3, "up"), ("vách núi", 0.85, 1, "up"), ("rừng", 0.95, 2, "down")]
for j, (n, c, ri, side) in enumerate(DOTS):
    x = BX0 + c * (BX1 - BX0)
    ar += f'<circle id="ps-d{j}" cx="{x:.0f}" cy="{BY}" r="17" fill="{REG[ri]}" stroke="#FFFFFF" stroke-width="5"/>'
    m += label(f"ps-dl{j}", f'{n} {vn(c, 2)}', x - 120, BY - 82 if side == "up" else BY + 28, 240, 32, INK, "center", 700)
m += svg(ar)
m += label("ps-e0", "c = 0 · attention gốc", 192, 816, 520, 34, INK, weight=800)
m += label("ps-e1", "c = 1 · đúng SCSA", 1208, 816, 520, 34, INK, "right", 800)
m += line("ps-end", "Không hàng nào bị cấm hết: hết NaN, vùng không cặp tự lùi về style chung.", 878, 40)
m += line("ps-src", "Dạng bias theo vùng đã có ở MAST 2026; cái mới: c tự động, lùi về style chung. Số c minh hoạ.", 938, 30, weight=500, color=INK2)
js = [WORDS(f"{sid}-tw", 0.1)]
for j in range(3):
    t = 0.4 + 0.35 * j
    js += [BLUR(f"#ps-f{j}", t), FADE(f"#ps-fd{j}", t + 0.1)]
    if j < 2: js += [DRAW(f"#ps-a{j}", t + 0.2, 0.3, 200), FADE(f"#ps-ah{j}", t + 0.45, 0.1)]
js += [BLUR("#ps-eq", 1.9, 0.25), FADE("#ps-eq-n", 2.1),
       DRAW("#ps-bar", 3.0, 0.6, 1400), FADE("#ps-t0", 3.0, 0.2), FADE("#ps-t1", 3.5, 0.2), BLUR("#ps-e0", 3.2), BLUR("#ps-e1", 3.6)]
for j in range(4):
    t = 4.3 + 0.25 * j
    js += ['tl.fromTo("#ps-d%d",{opacity:0,scale:0,transformOrigin:"50%% 50%%"},{opacity:1,scale:1,duration:0.4,ease:"expo.out"},%.2f);' % (j, t), FADE(f"#ps-dl{j}", t + 0.1)]
js += [BLUR("#ps-end", 5.8, 0.2), FADE("#ps-src", 5.9)]
S.append(dict(id=sid, label="Đề xuất: Soft-SCSA", dur=6.8, frags=[1.5, 2.6, 4.1, 5.5, 6.3], html=m, js="\n".join(js), title="Đề xuất: mặt nạ mềm theo độ tin cậy",
  notes="(xem notes.py)"))

# ---------------- ptest: kiểm chứng ----------------
sid = "ptest"
m = title(sid, "Kiểm chứng: cắt tranh, làm nhiễu bản đồ")
m += label("pt-a", "Lệch nhãn có kiểm soát", 192, 236, 820, 38, INK, weight=800)
m += label("pt-as", "cắt tranh, nên biết chắc vùng nào mất cặp", 192, 284, 820, 30, INK2, weight=500)
PW, PM = 150, 8
CUTS = [[], [(0, 0, 1, .27)], [(0, 0, 1, .27), (.07, .27, 1, .5)], [(0, 0, 1, .27), (.07, .27, 1, .5), (0, .6, .55, 1)]]
hz = hatch_def("pt-hatch")
for j, cuts in enumerate(CUTS):
    x = 192 + j * 190
    m += print_img(f"pt-p{j}", IMG + "29_paint.jpg", x, 340, PW, mat=PM)
    m += label(f"pt-pl{j}", f"{(0, 25, 50, 75)[j]}%", x, 512, PW + 2*PM, 32, INK, "center", 700)
    for (a, b, c, d) in cuts:
        hz += f'<rect class="pt-h{j}" x="{x+PM+a*PW:.0f}" y="{340+PM+b*PW:.0f}" width="{(c-a)*PW:.0f}" height="{(d-b)*PW:.0f}" fill="url(#pt-hatch)"/>'
m += svg(hz)
m += label("pt-b", "Nhiễu bản đồ có kiểm soát", 192, 590, 820, 38, INK, weight=800)
m += label("pt-bs", "dùng chính bản đồ tay của 69 bộ, làm hỏng dần", 192, 638, 820, 30, INK2, weight=500)
for j, (f, n) in enumerate((("29_paint_sem.png", "gốc"), ("29_paint_sem_n1.png", "lệch biên"), ("29_paint_sem_n2.png", "đổi nhãn"))):
    x = 192 + j * 190
    m += print_img(f"pt-m{j}", IMG + f, x, 690, PW - 20, mat=PM)
    m += label(f"pt-ml{j}", n, x - 10, 842, PW + 6, 30, INK, "center", 600)
m += label("pt-c", "So với", 1080, 236, 648, 38, INK, weight=800)
BL = ["Backbone gốc, không mặt nạ", "SCSA + map tay (giới hạn trên)", "SCSA + vùng tự động, mặt nạ cứng", "SCSA lùi cứng về toàn cục"]
for j, s_ in enumerate(BL):
    m += label(f"pt-c{j}", s_, 1080, 296 + j * 50, 648, 32, INK2, weight=500)
m += label("pt-c4", "Soft-SCSA", 1080, 296 + 4 * 50, 648, 34, INK, weight=800)
m += label("pt-d", "Thành công khi", 1080, 590, 648, 38, INK, weight=800)
OK = ["Nhãn khớp: SSL kém map tay ≤ 10%", f'Lệch nhãn: {acc("0%")} hỏng, hài hoà hơn', "Nhiễu tăng: tụt chậm hơn mặt nạ cứng"]
for j, s_ in enumerate(OK):
    m += label(f"pt-d{j}", s_, 1080, 646 + j * 64, 648, 32, INK, weight=600)
m += line("pt-src", "12 tuần · SANet, StyTr2 chạy trên máy · StyleID trên Colab · chi tiết trong proposal.", 920, 30, weight=500, color=INK2)
js = [WORDS(f"{sid}-tw", 0.1), BLUR("#pt-a", 0.3), FADE("#pt-as", 0.4)]
for j in range(4):
    t = 0.5 + 0.12 * j
    js += [PLACE(f"#pt-p{j}", t, 0.6), FADE(f"#pt-pl{j}", t + 0.3)]
    if CUTS[j]: js.append('tl.fromTo(".pt-h%d",{opacity:0},{opacity:1,duration:0.3},%.2f);' % (j, 1.1 + 0.15 * j))
js += [BLUR("#pt-b", 2.0), FADE("#pt-bs", 2.1)] + [PLACE(f"#pt-m{j}", 2.2 + 0.12 * j, 0.6) for j in range(3)] + [FADE(f"#pt-ml{j}", 2.5 + 0.12 * j) for j in range(3)]
js += [BLUR("#pt-c", 3.4)] + [FADE(f"#pt-c{j}", 3.5 + 0.1 * j) for j in range(4)] + [BLUR("#pt-c4", 4.0)]
js += [BLUR("#pt-d", 4.7)] + [BLUR(f"#pt-d{j}", 4.85 + 0.2 * j) for j in range(3)] + [FADE("#pt-src", 5.5)]
S.append(dict(id=sid, label="Kiểm chứng", dur=6.2, frags=[1.7, 3.1, 4.4, 5.8], html=m, js="\n".join(js), title="Kiểm chứng: cắt tranh, làm nhiễu bản đồ",
  notes="(xem notes.py)"))

# ---------------- psg: cùng độ tin cậy, đem sang StyleGallery ----------------
sid = "psg"
m = title(sid, "Cùng độ tin cậy, đem sang StyleGallery", ("StyleGallery",))
m += label("sg2-h", "StyleGallery: mặt nạ vẫn cứng", 192, 240, 760, 38, INK, weight=800)
SGL = ["Loss theo vùng xoá cứng về 0 điểm khác cụm", "Không có độ tin cậy; cụm không cặp: không nói",
       f'Bảng của SuRe: ArtFID 27,61, {acc("thua")} AD 24,70']
for j, s_ in enumerate(SGL):
    m += label(f"sg2-l{j}", s_, 192, 304 + j * 56, 760, 32, INK if j == 2 else INK2, weight=600 if j == 2 else 500)
m += print_img("sg2-fig", IMG + "stylegallery_fig1b.jpg", 1000, 240, 704, 290, fit="contain")
m += label("sg2-h2", "Soft-SG: mục tiêu của loss mang cùng prior", 192, 588, 1536, 38, INK, weight=800)
m += eq("sg2-eq", f'mục tiêu của cụm i = softmax( Q·{v("K", "s")}<sup style="font-size:28px">T</sup> + log {v("π", "i")} )·{v("V", "s")}', 644, size=46)
BX0, BX1, BY = 300, 1620, 790
bar = f'<path id="sg2-bar" d="M{BX0} {BY} L{BX1} {BY}" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
bar += f'<path id="sg2-t0" d="M{BX0} {BY-22} L{BX0} {BY+22}" stroke="{INK}" stroke-width="6"/><path id="sg2-t1" d="M{BX1} {BY-22} L{BX1} {BY+22}" stroke="{INK}" stroke-width="6"/>'
m += svg(bar)
m += label("sg2-mid", "mỗi cụm tự đứng giữa, theo độ tin cậy c", 560, 722, 800, 32, INK2, "center", 600)
m += label("sg2-e0", "c = 0 · Attention Distillation", 192, 818, 620, 34, INK, weight=800)
m += label("sg2-e1", "c = 1 · StyleGallery", 1108, 818, 620, 34, INK, "right", 800)
m += line("sg2-end", "Một module, hai họ mô hình: SCSA và StyleGallery.", 878, 40)
m += line("sg2-src", "AD: CVPR 2025 · StyleGallery: CVPR 2026 · ArtFID trên benchmark của SuRe (arXiv 2511.06365)", 936, 30, weight=500, color=INK2)
js = [WORDS(f"{sid}-tw", 0.1), BLUR("#sg2-h", 0.3)] + [FADE(f"#sg2-l{j}", 0.5 + 0.25 * j) for j in range(3)]
js += [PLACE("#sg2-fig", 1.9)]
js += [BLUR("#sg2-h2", 2.9), BLUR("#sg2-eq", 3.1, 0.25)]
js += [DRAW("#sg2-bar", 4.0, 0.6, 1400), FADE("#sg2-t0", 4.0, 0.2), FADE("#sg2-t1", 4.5, 0.2), BLUR("#sg2-e0", 4.2), BLUR("#sg2-e1", 4.6), FADE("#sg2-mid", 4.8)]
js += [BLUR("#sg2-end", 5.6, 0.2), FADE("#sg2-src", 5.7)]
S.append(dict(id=sid, label="Soft-SG", dur=6.6, frags=[1.5, 2.6, 3.7, 5.3, 6.2], html=m, js="\n".join(js), title="Cùng độ tin cậy, đem sang StyleGallery",
  notes="(xem notes.py)"))
