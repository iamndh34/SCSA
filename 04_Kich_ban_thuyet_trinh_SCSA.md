# Kịch bản thuyết trình SCSA (theo video)

*Xưng hô em – cô, dùng khi trình bày với giảng viên. Lời nói lấy từ video `scsa-video/renders/SCSA_thuyet_trinh.mp4`, chia theo đúng các bước của slide. Tổng thời lượng khoảng 32–33 phút.*

## Cách dùng

- Mở `slides_export/SCSA_trinh_chieu.html`. Nhấn **F** để toàn màn hình.
- Mỗi lần nhấn **→** (hoặc Space, hoặc click) là sang một bước. Mỗi **[▶ k]** dưới đây là một lần nhấn: bước 1 hiện sẵn khi vào slide, từ bước 2 trở đi thì nhấn rồi mới nói.
- Nhấn **P** để mở cửa sổ ghi chú cho người nói, có đồng hồ. **←** để lùi lại.
- Cột thời gian là mốc trong video, dùng để canh nhịp. Nói chậm hơn video một chút là bình thường; tổng 35 phút vẫn ổn.

## Mục lục

| # | Slide | Mốc video | Thời lượng |
|---|---|---|---|
| 1 | SCSA | 00:00 | 27 s |
| 2 | Cùng ảnh, cùng tranh, hai kết quả | 00:27 | 32 s |
| 3 | Năm chặng, theo khung của buổi seminar | 00:59 | 27 s |
| 4 | Chặng 1 · Style transfer là gì, đã đi tới đâu? | 01:26 | 7 s |
| 5 | Style transfer: giữ bố cục, thay lớp áo | 01:33 | 42 s |
| 6 | Vì sao quan trọng: style transfer dùng ở đâu | 02:15 | 49 s |
| 7 | Mười năm style transfer, sáu bước | 03:04 | 68 s |
| 8 | Cùng một cặp ảnh, bốn phương pháp | 04:12 | 76 s |
| 9 | Chặng 2 · Vì sao vách núi bị tô sai? | 05:28 | 10 s |
| 10 | Semantic: mỗi ảnh có thêm một bản đồ nhãn | 05:38 | 48 s |
| 11 | Bài toán: bộ bốn vào, một ảnh ra | 06:26 | 37 s |
| 12 | Ảnh được cắt thành lưới điểm | 07:03 | 38 s |
| 13 | Attention: hỏi, so, cân, trộn | 07:41 | 50 s |
| 14 | Softmax: chia trọng số theo độ giống | 08:31 | 33 s |
| 15 | Universal Attention: ai cũng nhìn tất cả | 09:04 | 36 s |
| 16 | Attention bằng một công thức | 09:40 | 35 s |
| 17 | Lỗi 1: lấy style từ sai vùng | 10:15 | 30 s |
| 18 | Lỗi 2 và 3: loang lổ, nhạt nhoà | 10:45 | 36 s |
| 19 | Ba lỗi, ba cách sửa | 11:21 | 28 s |
| 20 | SCSA trong một phút | 11:49 | 38 s |
| 21 | Chặng 3 · SCSA sửa thế nào? | 12:27 | 15 s |
| 22 | Toàn cảnh: SCSA nằm ở giữa | 12:42 | 60 s |
| 23 | SCA: hỏi bằng bản đồ nhãn | 13:42 | 44 s |
| 24 | AdaIN: đổi tông bằng hai con số | 14:26 | 34 s |
| 25 | S-AdaIN: đổi tông riêng từng vùng | 15:00 | 25 s |
| 26 | SSA: chỉ giữ một mảnh giống nhất | 15:25 | 42 s |
| 27 | Ba ma trận attention, nhìn là thấy khác | 16:07 | 35 s |
| 28 | SCA, SSA: cùng công thức, thêm mặt nạ M | 16:42 | 37 s |
| 29 | Trộn hai nhánh: chỉnh tông và nét | 17:19 | 43 s |
| 30 | Thuật toán SCSA: một lượt chạy, không train | 18:02 | 48 s |
| 31 | Cắm vào ba họ mô hình, không train lại | 18:50 | 40 s |
| 32 | Huấn luyện thế nào, và điểm mới ở đâu | 19:30 | 36 s |
| 33 | Chặng 4 · Sửa được bao nhiêu, kém ở đâu? | 20:06 | 13 s |
| 34 | Bốn thước đo, đọc trước khi xem số | 20:19 | 46 s |
| 35 | SSL: chấm style theo từng cặp vùng | 21:05 | 55 s |
| 36 | Kết quả thật trên ba họ mô hình | 22:00 | 41 s |
| 37 | Lỗi style theo vùng giảm 29–47% | 22:41 | 42 s |
| 38 | So với năm phương pháp semantic chuyên biệt | 23:23 | 39 s |
| 39 | Bỏ bớt một mảnh, lỗi tăng bao nhiêu? | 24:02 | 38 s |
| 40 | Điểm mạnh: đúng vùng mà không phải train | 24:40 | 34 s |
| 41 | Những điều SCSA chưa giải quyết | 25:14 | 39 s |
| 42 | Chặng 5 · Mang về gì, đi tiếp đâu? | 25:53 | 14 s |
| 43 | Chỉ lấy style từ vùng cùng nhãn | 26:07 | 27 s |
| 44 | Hướng phát triển: mỗi hạn chế một lối mở | 26:34 | 54 s |
| 45 | Bước tiếp: StyleGallery bỏ bản đồ nhãn | 27:28 | 42 s |
| 46 | Tranh không có trời: SCSA hỏng âm thầm | 28:10 | 60 s |
| 47 | Đề xuất: mặt nạ mềm theo độ tin cậy | 29:10 | 78 s |
| 48 | Cùng độ tin cậy, đem sang StyleGallery | 30:28 | 70 s |
| 49 | Kiểm chứng: cắt tranh, làm nhiễu bản đồ | 31:38 | 46 s |
| 50 | SCSA | 32:24 | 8 s |

## 1 · SCSA
*`cover` · 00:00 → 00:27 · khoảng 27 giây · 1 bước*

**[▶ 1]** Em chào cô. Hôm nay nhóm em trình bày về SCSA, một bài báo ở CVPR 2025. Nói gọn thì bài này dạy attention nhìn đúng vùng khi chuyển phong cách cho ảnh. Ba ảnh bên phải là ảnh thật trong repo của tác giả: một ảnh chụp Yosemite, một bức tranh núi, và kết quả tô ảnh theo tranh bằng SCSA. Cả buổi hôm nay nhóm em dùng đúng cặp ảnh này.

## 2 · Cùng ảnh, cùng tranh, hai kết quả
*`hook` · 00:27 → 00:59 · khoảng 32 giây · 3 bước*

**[▶ 1]** Em bắt đầu bằng một câu hỏi. Đây là hai kết quả thật trong bài báo, cùng một đầu vào. Bên trái là SANet, một mô hình có sẵn. Bên phải là SANet cộng SCSA.

**[▶ 2]** Cô nhìn vào vách núi lớn. SANet tô nó bằng màu kem của bầu trời, còn SCSA tô đúng màu xanh của núi.

**[▶ 3]** Vậy tại sao bên trái lại tô nhầm? Cả buổi hôm nay là để trả lời câu hỏi này.

## 3 · Năm chặng, theo khung của buổi seminar
*`roadmap` · 00:59 → 01:26 · khoảng 27 giây · 2 bước*

**[▶ 1]** Để trả lời, em sẽ đi qua năm chặng. Một: style transfer là gì. Hai: vì sao vách núi bị tô sai. Ba: SCSA sửa thế nào. Bốn: sửa được bao nhiêu, còn kém ở đâu. Và năm: mang về được gì, đi tiếp ra sao.

**[▶ 2]** Trong đó, chặng ba là trọng tâm.

---

## 4 · Chặng 1 · Style transfer là gì, đã đi tới đâu?
*`ch1` · 01:26 → 01:33 · khoảng 7 giây · 1 bước*

**[▶ 1]** Chặng một. Style transfer là gì, và nó đã đi tới đâu rồi?

## 5 · Style transfer: giữ bố cục, thay lớp áo
*`st` · 01:33 → 02:15 · khoảng 42 giây · 4 bước*

**[▶ 1]** Em bắt đầu từ định nghĩa. Ảnh chụp cho ta bố cục: trời ở trên, vách núi ở giữa, rừng ở dưới.

**[▶ 2]** Còn bức tranh cho lớp áo: màu sắc, nét cọ, bề mặt.

**[▶ 3]** Kết quả là bố cục cũ, khoác lớp áo mới. Cô để ý: trời mang màu kem của tranh, vách núi mang màu xanh của núi.

**[▶ 4]** Arbitrary style transfer nghĩa là một mô hình dùng được cho mọi bức tranh, không phải train lại. Vậy vách núi bị tô màu trời thì có tính là thành công không? Không ạ. Nó vẫn mặc áo của tranh, nhưng mặc sai chỗ.

## 6 · Vì sao quan trọng: style transfer dùng ở đâu
*`apps` · 02:15 → 03:04 · khoảng 49 giây · 4 bước*

**[▶ 1]** Làm đúng điều này thì được gì? Style transfer có ứng dụng thật. Ứng dụng Prisma năm 2016 đưa nó lên điện thoại. Phim ngắn Come Swim năm 2017 dùng nó để tô các cảnh quay theo tranh của đạo diễn.

**[▶ 2]** Stylized ImageNet dùng nó để đổi phong cách ảnh train, giúp mô hình nhận dạng bền hơn. Còn với chân dung hay phong cảnh, mỗi phần phải lấy nét từ đúng chỗ.

**[▶ 3]** Và đây là lý do chủ đề này quan trọng: kết quả của SANet, vách núi mang màu trời. Trong bất kỳ sản phẩm nào kể trên, ảnh này không dùng được.

**[▶ 4]** Mọi ứng dụng đều cần một điều: trời ra trời, núi ra núi. Đó chính là điều SCSA giải quyết.

## 7 · Mười năm style transfer, sáu bước
*`history` · 03:04 → 04:12 · khoảng 68 giây · 7 bước*

**[▶ 1]** Người ta đã làm việc này khoảng mười năm. Năm 2016, Gatys chỉnh từng pixel cho tới khi ảnh vừa giống bố cục, vừa giống màu tranh. Đẹp, nhưng chậm. Dưới mỗi mốc là ảnh nhóm em chạy lại trên chính cặp ảnh này.

**[▶ 2]** Năm 2017, AdaIN: một mạng cho mọi bức tranh, khớp tông cả ảnh. Nhanh, nhưng thô.

**[▶ 3]** Năm 2019, SANet đưa attention vào: mỗi điểm của ảnh tự đi tìm điểm giống nó trong tranh để lấy style.

**[▶ 4]** Năm 2022, StyTr2 làm cùng ý tưởng đó, nhưng bằng Transformer.

**[▶ 5]** Năm 2024, StyleID đưa attention vào bên trong Stable Diffusion.

**[▶ 6]** Và năm 2025, SCSA: attention biết nhãn vùng.

**[▶ 7]** Ba mô hình trong khung là chỗ SCSA cắm vào, từng cái một. SCSA không thay các mô hình này, nó chỉ thay khối attention bên trong.

## 8 · Cùng một cặp ảnh, bốn phương pháp
*`gens` · 04:12 → 05:28 · khoảng 76 giây · 6 bước*

**[▶ 1]** Nói suông thì khó thấy, nên nhóm em chạy lại các phương pháp trên đúng cặp ảnh này, cỡ 512 nhân 512. Cô để ý vách núi lớn bên trái. Trong tranh, vách núi màu xanh.

**[▶ 2]** Gatys tối ưu 300 bước, mất 26,8 giây. Ảnh khá đẹp, nhưng vách núi lại ngả hồng cam, là màu của dãy núi xa trong tranh.

**[▶ 3]** AdaIN chỉ mất 97 mili giây, nhanh hơn rất nhiều, nhưng mọi vùng khoác chung một tông đục.

**[▶ 4]** SANet dùng attention, 124 mili giây. Nhưng nó tìm style theo hình dáng, không theo nhãn, nên vách núi trắng như mây vì lấy màu trời. Đây đúng là lỗi em sẽ mổ xẻ ở chặng hai.

**[▶ 5]** Vẫn là SANet, nhưng cắm thêm SCSA và hai bản đồ nhãn. Trời màu kem, vách núi xanh, dãy xa hồng, đúng như trong tranh. Cái giá là 473 mili giây, và cần bản đồ nhãn.

**[▶ 6]** Tóm lại, ba cách đầu không biết nhãn vùng nên tô nhầm. SCSA chỉ lấy style từ vùng cùng nhãn. Thời gian ở đây đo trên một máy, chỉ để so thứ bậc.

---

## 9 · Chặng 2 · Vì sao vách núi bị tô sai?
*`ch2` · 05:28 → 05:38 · khoảng 10 giây · 1 bước*

**[▶ 1]** Chặng một cho ta câu trả lời: style transfer đã nhanh và đẹp, nhưng vẫn tô vách núi sai màu. Chặng hai hỏi tiếp: vì sao?

## 10 · Semantic: mỗi ảnh có thêm một bản đồ nhãn
*`maps` · 05:38 → 06:26 · khoảng 48 giây · 5 bước*

**[▶ 1]** Trước hết, em nói rõ đầu vào. Đây là ảnh chụp và bức tranh nhóm em dùng.

**[▶ 2]** SCSA cần thêm hai bản đồ nhãn, gọi là semantic map. Đây là file thật trong repo.

**[▶ 3]** Mỗi màu là một vùng: đỏ là trời, vàng là vách núi, xanh lá là rừng, xanh dương là dãy núi xa. Màu chỉ là mã nhãn, không phải màu thật.

**[▶ 4]** Yêu cầu là nối đúng cặp: trời với trời, vách núi với vách núi.

**[▶ 5]** Luật đơn giản lắm: mỗi vùng chỉ lấy style từ vùng cùng tên. Vậy ai vẽ bản đồ? Người dùng tự vẽ. Bài báo không tự sinh bản đồ, và đó là một hạn chế em sẽ quay lại sau.

## 11 · Bài toán: bộ bốn vào, một ảnh ra
*`task` · 06:26 → 07:03 · khoảng 37 giây · 3 bước*

**[▶ 1]** Giờ em phát biểu bài toán cho gọn. Đầu vào là bộ bốn: ảnh chụp, bản đồ của ảnh, bức tranh, bản đồ của tranh. Đầu ra là một ảnh.

**[▶ 2]** Ảnh ra phải đạt ba yêu cầu. Một, giữ bố cục. Hai, đúng vùng. Ba, dùng cho mọi bức tranh mà không train lại.

**[▶ 3]** Các mô hình attention hiện nay như SANet, StyTr2, StyleID đạt yêu cầu một và ba, nhưng hỏng yêu cầu hai. Muốn biết vì sao, em phải nhìn vào bên trong mô hình.

## 12 · Ảnh được cắt thành lưới điểm
*`grid` · 07:03 → 07:41 · khoảng 38 giây · 4 bước*

**[▶ 1]** Bước đầu tiên: ảnh được cắt thành lưới điểm. Đây là ảnh 512 nhân 512 pixel.

**[▶ 2]** Encoder cắt ảnh thành lưới. Ở đây em vẽ 12 nhân 12 cho dễ nhìn; mô hình thật dùng 64 nhân 64, tức là 4096 điểm.

**[▶ 3]** Mỗi điểm là một vector, mô tả mảng ảnh quanh nó: màu, cạnh, bề mặt. Không phải một pixel.

**[▶ 4]** Decoder vẽ lưới ngược lại thành ảnh. SCSA chỉ sửa ở giữa, trên lưới điểm này.

## 13 · Attention: hỏi, so, cân, trộn
*`attn` · 07:41 → 08:31 · khoảng 50 giây · 5 bước*

**[▶ 1]** Vậy mỗi điểm đi tìm style thế nào? Đó là attention. Cứ hình dung nó như tra từ điển, nhưng mềm. Một điểm vách núi của ảnh hỏi: style nào hợp với tôi? Đó là query.

**[▶ 2]** Nó đem đi so với các điểm của tranh. Mỗi điểm có key để so, và value để lấy về. Đường càng dày thì càng giống.

**[▶ 3]** Độ giống được đổi thành trọng số: 35, 63, 1 và 1 phần trăm.

**[▶ 4]** Màu chảy về theo trọng số, rồi trộn lại.

**[▶ 5]** Cô để ý: điểm vách núi này giống dãy xa và trời hơn là vách núi của tranh, nên 99 phần trăm màu lấy từ sai vùng. Các số ở đây là minh hoạ.

## 14 · Softmax: chia trọng số theo độ giống
*`softmax` · 08:31 → 09:04 · khoảng 33 giây · 3 bước*

**[▶ 1]** Bước cân đó làm bằng softmax. Điểm số độ giống: dãy xa khoảng 4,6, trời khoảng 4, vách núi và rừng chỉ khoảng 0,5.

**[▶ 2]** Softmax đổi điểm số thành phần trăm, cộng lại đủ 100: 35, 63, 1, 1.

**[▶ 3]** Điểm đang hỏi là vách núi, vậy mà dãy xa nhận tới 63 phần trăm. Tức là softmax chỉ nhìn độ giống, không hề nhìn nhãn vùng. Nhớ con số 63 này, lát nữa sẽ gặp lại.

## 15 · Universal Attention: ai cũng nhìn tất cả
*`ua` · 09:04 → 09:40 · khoảng 36 giây · 3 bước*

**[▶ 1]** Một điểm đã vậy, nếu tất cả các điểm cùng làm thì sao? Bài báo gọi khối này là Universal Attention, viết tắt UA. Bên trái là 144 điểm của ảnh, bên phải là 144 điểm của tranh.

**[▶ 2]** Mỗi điểm của ảnh nối tới những điểm tranh giống nó nhất. Đường đen là cùng vùng, đường hồng là sang vùng khác.

**[▶ 3]** Mỗi điểm nhìn tất cả, không ai hỏi điểm đó thuộc vùng nào. Với lưới thật 64 nhân 64, bảng so có tới 16 triệu ô.

## 16 · Attention bằng một công thức
*`uaf` · 09:40 → 10:15 · khoảng 35 giây · 5 bước*

**[▶ 1]** Cả quá trình này gói gọn trong một công thức. Có thể hiểu như tra cứu: Q là câu hỏi, K là nhãn của từng ngăn, V là đồ trong ngăn.

**[▶ 2]** Q là điểm vách núi đang hỏi; K và V là các điểm của tranh.

**[▶ 3]** Bước một: so, ra độ giống.

**[▶ 4]** Bước hai: softmax chia thành phần trăm.

**[▶ 5]** Bước ba: trộn màu theo phần trăm đó. Thấy chưa, công thức không hề nhắc tới nhãn vùng, nên mới lấy sai vùng.

## 17 · Lỗi 1: lấy style từ sai vùng
*`err1` · 10:15 → 10:45 · khoảng 30 giây · 4 bước*

**[▶ 1]** Giờ em đo xem nó tô sai bao nhiêu. Chạy UA cho cả 144 điểm, mỗi ô là màu mà điểm đó lấy về.

**[▶ 2]** Ô phủ hồng là ô lấy style từ vùng khác. Trung bình 36 phần trăm trọng số đi sang vùng sai, và dồn vào vách núi.

**[▶ 3]** So với kết quả thật của SANet: đúng chỗ đó, vách núi mang màu trời.

**[▶ 4]** Đó là lỗi một: lấy style từ sai vùng.

## 18 · Lỗi 2 và 3: loang lổ, nhạt nhoà
*`err23` · 10:45 → 11:21 · khoảng 36 giây · 3 bước*

**[▶ 1]** Nhưng sai vùng chưa phải lỗi duy nhất. Lỗi hai là loang lổ. Ở dải trời của SANet, cùng là trời mà mỗi chỗ một màu. Còn với SCSA, cả vùng trời một tông.

**[▶ 2]** Lỗi ba là nhạt nhoà. Kể cả khi lấy đúng vùng, trộn mềm nhiều mảnh lại sẽ ra một màu đục, mất nét cọ.

**[▶ 3]** Hai lỗi này kéo ngược nhau: sửa lỗi hai cần các điểm trong vùng giống nhau hơn, sửa lỗi ba lại cần mỗi điểm giữ nét riêng. Vì vậy SCSA cần hai cách nhìn.

## 19 · Ba lỗi, ba cách sửa
*`fixmap` · 11:21 → 11:49 · khoảng 28 giây · 4 bước*

**[▶ 1]** Gom lại, mỗi lỗi một cách sửa. Sai vùng thì sửa bằng luật cấm theo nhãn.

**[▶ 2]** Loang lổ thì sửa bằng SCA: cả vùng dùng chung một tông.

**[▶ 3]** Nhạt nhoà thì sửa bằng SSA: chỉ lấy một điểm, giữ nguyên nét cọ.

**[▶ 4]** Cả ba lỗi đều nằm trong attention gốc, và đó chính là ba thách thức SCSA giải quyết.

## 20 · SCSA trong một phút
*`minute` · 11:49 → 12:27 · khoảng 38 giây · 3 bước*

**[▶ 1]** Trước khi vào chi tiết, em tóm SCSA trong một phút. Khối attention chọn style theo kiểu trông giống, nên tô nhầm vùng.

**[▶ 2]** SCSA thêm bản đồ nhãn vào, để attention chỉ lấy style từ vùng cùng nhãn.

**[▶ 3]** Bên trong có hai cách nhìn. SCA nhìn cả vùng, lấy tông chung. SSA nhìn một điểm, lấy nét cọ. Tên gọi cũng kể đúng điều này: S là Semantic, nhãn vùng; C là Continuous, nhìn liền cả vùng; S là Sparse, chỉ một điểm; và A là Attention.

---

## 21 · Chặng 3 · SCSA sửa thế nào?
*`ch3` · 12:27 → 12:42 · khoảng 15 giây · 1 bước*

**[▶ 1]** Chặng hai trả lời: attention chọn style theo trông giống và không nhìn nhãn, nên sai vùng, loang lổ, nhạt nhoà. Sang chặng ba, phần trọng tâm: SCSA sửa thế nào?

## 22 · Toàn cảnh: SCSA nằm ở giữa
*`pipe` · 12:42 → 13:42 · khoảng 60 giây · 8 bước*

**[▶ 1]** Em bắt đầu từ sơ đồ toàn cảnh, vẽ theo SANet. Có bốn đầu vào: ảnh, bản đồ ảnh, tranh, bản đồ tranh. Encoder VGG biến cả bốn thành lưới điểm.

**[▶ 2]** Nhánh trên là SCA: hỏi bằng bản đồ, lấy tông chung của cả vùng.

**[▶ 3]** Nhánh dưới có hai bước: S-AdaIN đổi tông ảnh theo từng vùng, rồi SSA tìm một điểm giống nhất trong cùng vùng.

**[▶ 4]** Hai nhánh được trộn lại, cộng thêm bố cục của ảnh.

**[▶ 5]** Decoder vẽ ra kết quả, chính là SANet cộng SCSA.

**[▶ 6]** Nếu đổi sang StyTr2, hai đầu thành Transformer, còn phần giữa vẫn y nguyên.

**[▶ 7]** Đổi sang StyleID, hai đầu là Stable Diffusion, và SCSA nằm trong self-attention của U-Net.

**[▶ 8]** Tóm lại, hai đầu là của mô hình gốc, các khối ở giữa là SCSA.

## 23 · SCA: hỏi bằng bản đồ nhãn
*`sca` · 13:42 → 14:26 · khoảng 44 giây · 5 bước*

**[▶ 1]** Đi từng khối, bắt đầu với SCA. SCA khác UA ở hai chỗ. Chỗ thứ nhất: câu hỏi lấy từ bản đồ nhãn, không lấy từ ảnh.

**[▶ 2]** Bản đồ là mảng màu phẳng, nên mọi điểm vách núi hỏi gần như cùng một câu.

**[▶ 3]** Chỗ thứ hai: khác nhãn thì cấm. Trọng số chia đều cho mọi điểm vách núi của tranh.

**[▶ 4]** Kết quả là mỗi điểm vách núi nhận cùng một màu, là trung bình của vách núi trong tranh. Làm tương tự cho các vùng khác, em được bức ghép bên phải.

**[▶ 5]** Liền mạch, đúng vùng, hết loang lổ. Nhưng cái giá là phẳng, mất nét cọ.

## 24 · AdaIN: đổi tông bằng hai con số
*`adain` · 14:26 → 15:00 · khoảng 34 giây · 4 bước*

**[▶ 1]** Nhánh dưới bắt đầu bằng S-AdaIN. Để hiểu nó, em nhắc lại AdaIN. Tông của một ảnh tóm trong hai số: miu là màu trung bình, xích-ma là độ tương phản.

**[▶ 2]** Bức tranh cũng có miu và xích-ma riêng của nó.

**[▶ 3]** Bỏ miu, xích-ma của ảnh, khoác miu, xích-ma của tranh vào, cả ảnh ngả về tông của tranh.

**[▶ 4]** Nhưng chỉ có một cặp số cho cả ảnh, nên trời, vách núi, rừng đều bị kéo về cùng một tông.

## 25 · S-AdaIN: đổi tông riêng từng vùng
*`sadain` · 15:00 → 15:25 · khoảng 25 giây · 4 bước*

**[▶ 1]** S-AdaIN sửa đúng chỗ đó. Đây là ảnh gốc.

**[▶ 2]** Với AdaIN cả ảnh, mọi vùng ngả chung một tông.

**[▶ 3]** Còn S-AdaIN tính riêng cho từng vùng nhãn: vách núi nhận tông xanh của vách núi trong tranh, dãy xa nhận tông hồng.

**[▶ 4]** Mục đích là để SSA so độ giống trên cùng một thang màu với tranh.

## 26 · SSA: chỉ giữ một mảnh giống nhất
*`ssa` · 15:25 → 16:07 · khoảng 42 giây · 5 bước*

**[▶ 1]** Tông đã đúng vùng, giờ lấy nét cọ bằng SSA. SSA hỏi bằng ảnh đã qua S-AdaIN. Đây là một điểm vách núi đang hỏi.

**[▶ 2]** Khác nhãn thì cấm, chỉ còn lại vùng vách núi của tranh.

**[▶ 3]** Trong vùng đó, chỉ giữ đúng một điểm giống nhất. Còn một điểm thì trọng số là 100 phần trăm, tức là chép nguyên mảnh đó.

**[▶ 4]** Làm cho cả 144 điểm, mỗi ô là một mảnh tranh thật, giữ nguyên nét cọ.

**[▶ 5]** Hết nhạt nhoà. Ý tưởng này giống Style-Swap năm 2016, nhưng được khoá trong vùng ngữ nghĩa.

## 27 · Ba ma trận attention, nhìn là thấy khác
*`matrices` · 16:07 → 16:42 · khoảng 35 giây · 4 bước*

**[▶ 1]** Giờ em đặt ba cách cạnh nhau bằng ma trận attention. Hàng là điểm của ảnh, cột là điểm của tranh, ô càng đậm thì trọng số càng lớn. UA dày đặc, và ô hồng là trọng số tràn sang vùng khác.

**[▶ 2]** SCA gạch bỏ các khối khác nhãn, phần còn lại đều nhau. Hết loang lổ.

**[▶ 3]** SSA giữ đúng một ô mỗi hàng, luôn nằm trong khối đúng. Hết nhạt nhoà.

**[▶ 4]** Cả buổi mà chỉ nhớ được một hình thì nhớ hình này.

## 28 · SCA, SSA: cùng công thức, thêm mặt nạ M
*`maskf` · 16:42 → 17:19 · khoảng 37 giây · 5 bước*

**[▶ 1]** Ba ma trận khác nhau chỉ nhờ một thứ thêm vào công thức: mặt nạ M. M bằng 0 là được lấy, âm vô cùng là bị cấm.

**[▶ 2]** Vẫn là bốn con số độ giống cũ.

**[▶ 3]** Điểm đang hỏi là vách núi, nên ba vùng khác bị cộng âm vô cùng, kể cả dãy xa đang cao điểm nhất.

**[▶ 4]** Sau softmax, ô bị cấm còn 0 phần trăm. Vách núi chỉ có 1 phần trăm, nhưng còn lại một mình nên nhận trọn 100 phần trăm.

**[▶ 5]** SCA và SSA dùng chung công thức này, chỉ khác cách đặt M.

## 29 · Trộn hai nhánh: chỉnh tông và nét
*`mix` · 17:19 → 18:02 · khoảng 43 giây · 5 bước*

**[▶ 1]** Có hai nhánh rồi, vậy trộn thế nào? Kết quả cuối trộn tông chung của SCA với nét cọ của SSA. Đây là SSA thuần: sắc nét, nhưng màu nhảy giữa các ô.

**[▶ 2]** Còn đây là SCA thuần: mỗi vùng một màu, đều nhưng phẳng.

**[▶ 3]** SANet trộn 0,7 phần SCA và 0,3 phần SSA: màu đều theo vùng, mà vẫn thấy vệt cọ.

**[▶ 4]** Và đây là kết quả thật của SANet cộng SCSA.

**[▶ 5]** Viết gọn lại: kết quả bằng alpha một nhân SCA, cộng alpha hai nhân SSA, cộng bố cục.

## 30 · Thuật toán SCSA: một lượt chạy, không train
*`algo` · 18:02 → 18:50 · khoảng 48 giây · 5 bước*

**[▶ 1]** Gom tất cả thành thuật toán trên một trang. Bước một, encoder biến đầu vào thành lưới điểm. Bước hai, K-Means tạo mặt nạ nhãn từ hai bản đồ.

**[▶ 2]** Bước ba, SCA cho tông chung. Bước bốn, S-AdaIN đổi tông từng vùng. Bước năm, SSA cho nét cọ.

**[▶ 3]** Bước sáu, trộn lại, rồi decoder vẽ thành ảnh. Không vòng lặp, không train, chỉ một lượt chạy.

**[▶ 4]** Có điều: với lưới 64 nhân 64, mỗi bảng có gần 17 triệu ô, và SCSA tính đủ rồi mới cấm, nên tốn hơn mô hình gốc.

**[▶ 5]** Bước hai đến sáu là phần SCSA thêm vào.

## 31 · Cắm vào ba họ mô hình, không train lại
*`plug` · 18:50 → 19:30 · khoảng 40 giây · 5 bước*

**[▶ 1]** Thuật toán này cắm vào ba mô hình thế nào? SANet là mạng CNN, ở giữa có một khối attention.

**[▶ 2]** SCSA thay đúng khối đó; encoder, decoder và trọng số gốc giữ nguyên.

**[▶ 3]** StyTr2 là Transformer: SCSA thay attention giữa ảnh và tranh trong Transformer decoder.

**[▶ 4]** StyleID dùng Stable Diffusion: SCSA thay self-attention của U-Net.

**[▶ 5]** Ba kiến trúc rất khác nhau, nhưng đều có một khối attention giữa ảnh và tranh. SCSA thay đúng khối đó, và không cần train lại.

## 32 · Huấn luyện thế nào, và điểm mới ở đâu
*`train` · 19:30 → 20:06 · khoảng 36 giây · 3 bước*

**[▶ 1]** Một câu hỏi hay gặp: SCSA train thế nào? Câu trả lời là không train. Các mô hình nền đã được train sẵn trên MS-COCO và WikiArt, hoặc là Stable Diffusion có sẵn. SCSA không thêm tham số, không thêm loss.

**[▶ 2]** Điểm mới gồm SCA, SSA, S-AdaIN, khả năng cắm vào ba họ mô hình, và thước đo SSL.

**[▶ 3]** Cái mới nằm ở luật cấm theo nhãn, không nằm ở trọng số. Vì vậy thử trên mô hình có sẵn rất rẻ.

---

## 33 · Chặng 4 · Sửa được bao nhiêu, kém ở đâu?
*`ch4` · 20:06 → 20:19 · khoảng 13 giây · 1 bước*

**[▶ 1]** Chặng ba trả lời: SCSA cấm vùng khác nhãn; SCA lấy tông chung, SSA lấy nét cọ. Chặng bốn hỏi: sửa được bao nhiêu, và còn kém ở đâu?

## 34 · Bốn thước đo, đọc trước khi xem số
*`metrics` · 20:19 → 21:05 · khoảng 46 giây · 5 bước*

**[▶ 1]** Trước khi xem số, em cần biết đo bằng gì. Có bốn thước đo. SSL, Semantic Style Loss: so style theo từng cặp vùng cùng nhãn. Thấp là tốt.

**[▶ 2]** FID: cả tập kết quả có trông giống tranh không. Thấp là tốt.

**[▶ 3]** CFSD: kết quả còn giữ bố cục của ảnh gốc không. Thấp là tốt.

**[▶ 4]** Và khảo sát người xem, 1200 phiếu. Cao là tốt.

**[▶ 5]** Có điều SSL do chính tác giả đề xuất, và đo đúng điều SCSA tối ưu. Nên phải nhìn thêm FID và CFSD.

## 35 · SSL: chấm style theo từng cặp vùng
*`sslx` · 21:05 → 22:00 · khoảng 55 giây · 5 bước*

**[▶ 1]** SSL là thước đo chính, nên em nói kỹ một chút. Nó cắt kết quả và tranh theo bản đồ nhãn, rồi so từng cặp vùng: so trung bình miu và độ lệch chuẩn xích-ma của đặc trưng.

**[▶ 2]** Thực chất đây là loss style của AdaIN, chỉ khác là tính riêng trong từng vùng. Bài báo chỉ mô tả bằng lời, công thức này em viết lại từ mô tả đó.

**[▶ 3]** Vì sao phải theo vùng? Em thử minh hoạ trên bốn ảnh lúc nãy: nếu so cả bức, SANet cộng SCSA lại tệ nhất.

**[▶ 4]** Nhưng so từng vùng thì thứ hạng đảo ngược: SCSA được 21, ba cách kia từ 85 đến 95.

**[▶ 5]** Tức là lỗi tô nhầm vùng chỉ lộ ra khi so theo vùng. Nhưng SSL dùng chính bản đồ nhãn của SCSA, nên luôn phải đọc kèm FID và CFSD.

## 36 · Kết quả thật trên ba họ mô hình
*`results` · 22:00 → 22:41 · khoảng 41 giây · 4 bước*

**[▶ 1]** Giờ xem ảnh kết quả trước. Đây là kết quả thật trong bài báo. Hàng đầu là cặp ảnh nhóm em dùng: vách núi chuyển từ màu trời sang màu núi.

**[▶ 2]** Với StyTr2, ví dụ thác nước: dòng thác trắng và đá tối được giữ đúng.

**[▶ 3]** Với StyleID, ví dụ chân dung: áo, mặt, nền lấy nét từ đúng vùng.

**[▶ 4]** Để so cho công bằng, nhóm em chạy lại cả ba mô hình trên cặp ảnh này. Hàng trên, mô hình gốc tô vách núi màu mây. Hàng dưới, khi cắm SCSA: trời kem, vách núi xanh, dãy xa hồng.

## 37 · Lỗi style theo vùng giảm 29–47%
*`ssl` · 22:41 → 23:23 · khoảng 42 giây · 3 bước*

**[▶ 1]** Giờ đến số. SSL của mô hình gốc: SANet 1,66; StyTr2 1,98; StyleID 1,75.

**[▶ 2]** Cộng SCSA vào: 0,88; 1,22; 1,24. Lỗi style theo vùng giảm 47, 38 và 29 phần trăm.

**[▶ 3]** FID tốt hơn nhẹ ở cả ba. Riêng StyleID cộng SCSA giữ bố cục kém hơn, CFSD tăng từ 0,092 lên 0,118, đó là cái giá. Người xem chọn bản có SCSA từ 78 đến 84 phần trăm.

## 38 · So với năm phương pháp semantic chuyên biệt
*`compare` · 23:23 → 24:02 · khoảng 39 giây · 4 bước*

**[▶ 1]** So với năm phương pháp semantic chuyên biệt thì sao? Xếp theo SSL, SANet cộng SCSA đứng đầu, 0,88.

**[▶ 2]** StyTr2 cộng SCSA thì tốt nhất cả bảng về FID và CFSD.

**[▶ 3]** GLStyleNet có SSL thứ hai, nhưng CFSD gấp khoảng bốn lần: đúng vùng mà vỡ bố cục. Vì vậy phải đọc nhiều thước đo cùng lúc.

**[▶ 4]** STROTSS phải tối ưu lại cho từng ảnh, trong khi SANet cộng SCSA chỉ chạy một lượt mà vẫn đứng đầu SSL.

## 39 · Bỏ bớt một mảnh, lỗi tăng bao nhiêu?
*`ablation` · 24:02 → 24:40 · khoảng 38 giây · 5 bước*

**[▶ 1]** Mỗi khối góp bao nhiêu? Bài báo bỏ từng khối ra thử, trên StyleID. Đủ cả ba khối: 1,245.

**[▶ 2]** Bỏ SSA: 1,33, mất texture.

**[▶ 3]** Bỏ S-AdaIN: 1,76, tông từng vùng kém chính xác.

**[▶ 4]** Bỏ SCA: 2,30, gần gấp đôi, lệch màu giữa các vùng.

**[▶ 5]** Thiếu khối nào thì SSL cũng tăng. SCA lo tông chung, SSA lo nét cọ.

## 40 · Điểm mạnh: đúng vùng mà không phải train
*`strengths` · 24:40 → 25:14 · khoảng 34 giây · 5 bước*

**[▶ 1]** Gom lại thành điểm mạnh. Một: không train, cắm là chạy.

**[▶ 2]** Hai: tổng quát cho cả CNN, Transformer và Diffusion.

**[▶ 3]** Ba: hai nhánh bổ trợ nhau, có hệ số để chỉnh tông và nét.

**[▶ 4]** Bốn: người xem đồng ý, chọn bản có SCSA trong 78 đến 84 phần trăm số cặp.

**[▶ 5]** Năm: dễ giải thích, nhìn ma trận attention là biết mỗi điểm lấy style từ đâu.

## 41 · Những điều SCSA chưa giải quyết
*`limits` · 25:14 → 25:53 · khoảng 39 giây · 3 bước*

**[▶ 1]** Giờ tới mặt còn lại: những gì SCSA chưa làm được. Một: phải có bản đồ nhãn, và nhãn hai bên phải khớp nhau.

**[▶ 2]** Hai: SSA chỉ lấy một điểm, nên một mảnh tranh có thể bị dùng lại nhiều lần. Trên lưới minh hoạ, có một mảnh bị dùng tới 19 lần.

**[▶ 3]** Thêm nữa: chỉ 91 bộ dữ liệu tự tuyển, thước SSL do tác giả tự đặt, chạy chậm và tốn bộ nhớ hơn. Và khi một vùng của ảnh không có vùng cùng nhãn bên tranh, bài báo không nói xử lý thế nào. Điểm này em sẽ quay lại ở cuối.

---

## 42 · Chặng 5 · Mang về gì, đi tiếp đâu?
*`ch5` · 25:53 → 26:07 · khoảng 14 giây · 1 bước*

**[▶ 1]** Chặng bốn trả lời: lỗi theo vùng giảm 29 đến 47 phần trăm, không cần train lại; đổi lại cần bản đồ nhãn và chạy chậm hơn. Sang chặng cuối: mang về gì, và đi tiếp đâu.

## 43 · Chỉ lấy style từ vùng cùng nhãn
*`summary` · 26:07 → 26:34 · khoảng 27 giây · 3 bước*

**[▶ 1]** Nếu chỉ mang về một câu, thì đó là: chỉ lấy style từ vùng cùng nhãn.

**[▶ 2]** Đây cũng là câu trả lời cho câu hỏi đầu buổi: SANet tô vách núi sai màu vì attention không biết nhãn vùng, còn SCSA cấm điều đó.

**[▶ 3]** SCA lấy tông chung, SSA giữ nét cọ. Không train lại, mà lỗi theo vùng giảm 29 đến 47 phần trăm.

## 44 · Hướng phát triển: mỗi hạn chế một lối mở
*`future` · 26:34 → 27:28 · khoảng 54 giây · 6 bước*

**[▶ 1]** Từ các hạn chế, em mở ra hướng đi tiếp. Một: bản đồ nhãn đang vẽ tay. Hướng đi là dùng SAM 2 tự chia vùng, rồi ghép vùng với vùng bằng DINOv2 và CLIP.

**[▶ 2]** Hai: vùng không có cặp. Hướng đi là lùi mềm về style chung của cả tranh, tuỳ độ tin cậy của phép ghép.

**[▶ 3]** Ba: bản đồ chỉ cần sai một chút là vùng đó lấy style sai hẳn. Hướng đi là mặt nạ mềm, ghép không chắc thì tin ít, chứ không cấm hẳn.

**[▶ 4]** Bốn: tốn bộ nhớ. Hướng đi là tính riêng từng vùng.

**[▶ 5]** Năm: SSA top-1 dễ lặp texture. Hướng đi là top-k có nhiệt độ.

**[▶ 6]** Ba hướng đầu có chung một gốc là mặt nạ cứng, và đó chính là proposal của nhóm em.

## 45 · Bước tiếp: StyleGallery bỏ bản đồ nhãn
*`next` · 27:28 → 28:10 · khoảng 42 giây · 4 bước*

**[▶ 1]** Hướng thứ nhất thì đã có người làm rồi. Nhắc lại, SCSA cần bộ bốn đầu vào, trong đó có hai bản đồ người dùng phải vẽ.

**[▶ 2]** StyleGallery, ở CVPR 2026, chỉ cần ảnh và một hoặc nhiều tranh, không cần bản đồ.

**[▶ 3]** Nó tự chia vùng bằng K-Means trên đặc trưng của Stable Diffusion, ghép vùng theo độ giống, rồi tô theo từng vùng. Cũng không train.

**[▶ 4]** Đổi lại, mỗi ảnh mất khoảng 30 giây, và chính tác giả thừa nhận: cụm sai thì ảnh bị tô vỡ từng phần. Tức là StyleGallery vẫn dùng mặt nạ cứng, chỉ là theo cụm.

## 46 · Tranh không có trời: SCSA hỏng âm thầm
*`pfail` · 28:10 → 29:10 · khoảng 60 giây · 5 bước*

**[▶ 1]** Proposal của nhóm bắt đầu từ một lỗi mà nhóm tìm thấy. Em quay lại ảnh Yosemite với bốn vùng: trời, vách núi, rừng, dãy xa.

**[▶ 2]** Giờ em cắt bỏ phần trời của tranh. Tranh không còn vùng trời nữa. Điều này rất hay gặp với ảnh thật: ảnh có thứ mà tranh không vẽ.

**[▶ 3]** Lấy một điểm trời của ảnh. Vì tranh không còn trời, cả hàng attention bị cấm.

**[▶ 4]** Code gốc gán số âm lớn nhất thay cho âm vô cùng, nên softmax chia đều. Cả SCA và SSA trả về trung bình của cả tranh: không báo lỗi gì, nhưng không còn đúng vùng nữa.

**[▶ 5]** Tệ hơn ở S-AdaIN: code chia cho số điểm của vùng tranh, mà số điểm bằng 0, nên ra NaN, và NaN lan ra toàn ảnh. Nhóm đã đọc code gốc và chạy lại đúng công thức; chạy trên ảnh thật sẽ là bước đầu tiên của proposal.

## 47 · Đề xuất: mặt nạ mềm theo độ tin cậy
*`psoft` · 29:10 → 30:28 · khoảng 78 giây · 5 bước*

**[▶ 1]** Vậy sửa thế nào? Đề xuất của nhóm em là Soft-SCSA. SAM 2 tự chia vùng, ghép vùng với vùng bằng DINOv2 và CLIP, và mỗi vùng ảnh có một độ tin cậy c.

**[▶ 2]** Em thay mặt nạ cứng bằng một prior pi. Với xác suất c, điểm ảnh tin vào phép ghép; với xác suất một trừ c, nó nhìn cả tranh. S-AdaIN dùng cùng trọng số, nên không bao giờ chia cho 0.

**[▶ 3]** Tính chất quan trọng nhất: c bằng 0 thì được đúng attention gốc, c bằng 1 thì được đúng SCSA. Hai cách là hai đầu của cùng một công thức.

**[▶ 4]** Mỗi vùng tự đứng ở một điểm trên thanh này. Rừng và vách núi ghép chắc nên gần SCSA. Trời không có cặp nên gần attention gốc. Các số ở đây là minh hoạ.

**[▶ 5]** Không còn hàng nào bị cấm hết, nên hết NaN, và vùng không có cặp tự lùi về style chung. Nói thật về độ mới: tự sinh mặt nạ đã có người làm, và cách cộng khối lượng theo vùng vào attention cũng đã có ở MAST năm 2026. Cái mới của nhóm là khối lượng lấy từ độ tin cậy ghép tự động, và phần không chắc thì lùi về style chung của tranh, chứ không giữ nguyên nội dung.

## 48 · Cùng độ tin cậy, đem sang StyleGallery
*`psg` · 30:28 → 31:38 · khoảng 70 giây · 5 bước*

**[▶ 1]** Cùng độ tin cậy này có đem sang StyleGallery được không? StyleGallery tự chia vùng, nhưng trong loss theo vùng nó xoá cứng mọi điểm khác cụm. Nó không có độ tin cậy, cũng không nói gì về cụm không có cặp. Trên bảng của SuRe, StyleGallery còn thua cả Attention Distillation không dùng vùng; trên bảng của chính tác giả thì ngược lại. Tức là mặt nạ cứng lúc giúp, lúc hại.

**[▶ 2]** Đây là hình gốc của StyleGallery: gom cụm, ghép cụm, rồi tối ưu ảnh theo từng cặp cụm.

**[▶ 3]** Đề xuất thứ hai của nhóm là Soft-SG: giữ nguyên phần gom cụm và ghép cụm, chỉ thay mục tiêu xoá cứng trong loss bằng một mục tiêu attention có cùng prior pi như Soft-SCSA.

**[▶ 4]** Hai đầu lại khớp: c bằng 0 thì đúng loss của Attention Distillation, c bằng 1 thì đúng loss của StyleGallery. Cụm ghép chắc học style theo vùng, cụm không chắc học style chung của cả tranh.

**[▶ 5]** Vậy là một module dùng được cho hai họ mô hình: SCSA và StyleGallery. Phần này cần GPU, khoảng 15 đến 20 giờ trên Colab.

## 49 · Kiểm chứng: cắt tranh, làm nhiễu bản đồ
*`ptest` · 31:38 → 32:24 · khoảng 46 giây · 4 bước*

**[▶ 1]** Làm sao biết mềm thật sự tốt hơn cứng? Thứ nhất, nhóm cắt tranh để vùng biến mất, nhờ vậy biết chắc vùng nào mất cặp. Có bốn mức lệch: 0, 25, 50 và 75 phần trăm.

**[▶ 2]** Thứ hai, làm nhiễu bản đồ tay: lệch biên, đổi nhãn từng mảng. Với StyleGallery thì làm hỏng cụm theo cùng cách.

**[▶ 3]** Nhóm so với mô hình gốc, SCSA với bản đồ tay, SCSA với vùng tự động, và SCSA lùi cứng về toàn cục.

**[▶ 4]** Thành công khi: nhãn khớp thì không kém bản đồ tay quá 10 phần trăm; lệch nhãn thì không hỏng; nhiễu tăng thì chất lượng tụt chậm hơn. Kế hoạch dự kiến trong 12 tuần.

## 50 · SCSA
*`end` · 32:24 → 32:32 · khoảng 8 giây · 1 bước*

**[▶ 1]** Phần trình bày của nhóm em đến đây là hết. Em cảm ơn cô đã lắng nghe ạ.
