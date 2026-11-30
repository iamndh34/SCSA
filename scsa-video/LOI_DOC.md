# Lời đọc video SCSA (giọng NamMinh, giọng thuyết trình)

Mỗi slide một mục `## số id`. Mỗi gạch đầu dòng là lời đọc của một bước, đúng thứ tự bước trong slide; số gạch phải bằng số bước. Gạch `- (lặng)` là bước chỉ có hình, không đọc. Thuật ngữ tiếng Anh giữ nguyên chữ.

## 01 cover
- Chào mọi người. Hôm nay mình kể về SCSA, một bài báo ở CVPR 2025. Nói gọn thì bài này dạy attention nhìn đúng vùng khi chuyển phong cách cho ảnh. Ba ảnh bên phải là ảnh thật trong repo của tác giả: một ảnh chụp Yosemite, một bức tranh núi, và kết quả tô ảnh theo tranh bằng SCSA. Cả buổi hôm nay mình dùng đúng cặp ảnh này.

## 02 hook
- Mình bắt đầu bằng một câu hỏi. Đây là hai kết quả thật trong bài báo, cùng một đầu vào. Bên trái là SANet, một mô hình có sẵn. Bên phải là SANet cộng SCSA.
- Nhìn vách núi lớn xem. SANet tô nó bằng màu kem của bầu trời, còn SCSA tô đúng màu xanh của núi.
- Vậy tại sao bên trái lại tô nhầm? Cả buổi hôm nay là để trả lời câu này, cứ giữ nó trong đầu đã.

## 03 roadmap
- Để trả lời, mình sẽ đi qua năm chặng. Một: style transfer là gì. Hai: vì sao vách núi bị tô sai. Ba: SCSA sửa thế nào. Bốn: sửa được bao nhiêu, còn kém ở đâu. Và năm: mang về được gì, đi tiếp ra sao.
- Trong đó, chặng ba là trọng tâm.

## 04 ch1
- Chặng một. Style transfer là gì, và nó đã đi tới đâu rồi?

## 05 st
- Mình bắt đầu từ định nghĩa. Ảnh chụp cho mình bố cục: trời ở trên, vách núi ở giữa, rừng ở dưới.
- Còn bức tranh cho lớp áo: màu sắc, nét cọ, bề mặt.
- Kết quả là bố cục cũ, khoác lớp áo mới. Để ý: trời mang màu kem của tranh, vách núi mang màu xanh của núi.
- Arbitrary style transfer nghĩa là một mô hình dùng được cho mọi bức tranh, không phải train lại. Vậy vách núi bị tô màu trời thì có tính là thành công không? Không đâu. Nó vẫn mặc áo của tranh, nhưng mặc sai chỗ.

## 06 apps
- Làm đúng điều này thì được gì? Style transfer có ứng dụng thật. Ứng dụng Prisma năm 2016 đưa nó lên điện thoại. Phim ngắn Come Swim năm 2017 dùng nó để tô các cảnh quay theo tranh của đạo diễn.
- Stylized ImageNet dùng nó để đổi phong cách ảnh train, giúp mô hình nhận dạng bền hơn. Còn với chân dung hay phong cảnh, mỗi phần phải lấy nét từ đúng chỗ.
- Và đây là lý do chủ đề này quan trọng: kết quả của SANet, vách núi mang màu trời. Trong bất kỳ sản phẩm nào kể trên, ảnh này không dùng được.
- Mọi ứng dụng đều cần một điều: trời ra trời, núi ra núi. Đó chính là điều SCSA giải quyết.

## 07 history
- Người ta đã làm việc này khoảng mười năm. Năm 2016, Gatys chỉnh từng pixel cho tới khi ảnh vừa giống bố cục, vừa giống màu tranh. Đẹp, nhưng chậm. Dưới mỗi mốc là ảnh nhóm mình chạy lại trên chính cặp ảnh này.
- Năm 2017, AdaIN: một mạng cho mọi bức tranh, khớp tông cả ảnh. Nhanh, nhưng thô.
- Năm 2019, SANet đưa attention vào: mỗi điểm của ảnh tự đi tìm điểm giống nó trong tranh để lấy style.
- Năm 2022, StyTr2 làm cùng ý tưởng đó, nhưng bằng Transformer.
- Năm 2024, StyleID đưa attention vào bên trong Stable Diffusion.
- Và năm 2025, SCSA: attention biết nhãn vùng.
- Ba mô hình trong khung là chỗ SCSA cắm vào, từng cái một. SCSA không thay các mô hình này, nó chỉ thay khối attention bên trong.

## 08 gens
- Nói suông thì khó thấy, nên nhóm mình chạy lại các phương pháp trên đúng cặp ảnh này, cỡ 512 nhân 512. Để ý vách núi lớn bên trái. Trong tranh, vách núi màu xanh.
- Gatys tối ưu 300 bước, mất 26,8 giây. Ảnh khá đẹp, nhưng vách núi lại ngả hồng cam, là màu của dãy núi xa trong tranh.
- AdaIN chỉ mất 97 mili giây, nhanh hơn rất nhiều, nhưng mọi vùng khoác chung một tông đục.
- SANet dùng attention, 124 mili giây. Nhưng nó tìm style theo hình dáng, không theo nhãn, nên vách núi trắng như mây vì lấy màu trời. Đây đúng là lỗi mình sẽ mổ xẻ ở chặng hai.
- Vẫn là SANet, nhưng cắm thêm SCSA và hai bản đồ nhãn. Trời màu kem, vách núi xanh, dãy xa hồng, đúng như trong tranh. Cái giá là 473 mili giây, và cần bản đồ nhãn.
- Tóm lại, ba cách đầu không biết nhãn vùng nên tô nhầm. SCSA chỉ lấy style từ vùng cùng nhãn. Thời gian ở đây đo trên một máy, chỉ để so thứ bậc.

## 09 ch2
- Chặng một cho mình câu trả lời: style transfer đã nhanh và đẹp, nhưng vẫn tô vách núi sai màu. Chặng hai hỏi tiếp: vì sao?

## 10 maps
- Trước hết, mình nói rõ đầu vào. Đây là ảnh chụp và bức tranh của mình.
- SCSA cần thêm hai bản đồ nhãn, gọi là semantic map. Đây là file thật trong repo.
- Mỗi màu là một vùng: đỏ là trời, vàng là vách núi, xanh lá là rừng, xanh dương là dãy núi xa. Màu chỉ là mã nhãn, không phải màu thật.
- Yêu cầu là nối đúng cặp: trời với trời, vách núi với vách núi.
- Luật đơn giản lắm: mỗi vùng chỉ lấy style từ vùng cùng tên. Vậy ai vẽ bản đồ? Người dùng tự vẽ. Bài báo không tự sinh bản đồ, và đó là một hạn chế mình sẽ quay lại sau.

## 11 task
- Giờ mình phát biểu bài toán cho gọn. Đầu vào là bộ bốn: ảnh chụp, bản đồ của ảnh, bức tranh, bản đồ của tranh. Đầu ra là một ảnh.
- Ảnh ra phải đạt ba yêu cầu. Một, giữ bố cục. Hai, đúng vùng. Ba, dùng cho mọi bức tranh mà không train lại.
- Các mô hình attention hiện nay như SANet, StyTr2, StyleID đạt yêu cầu một và ba, nhưng hỏng yêu cầu hai. Muốn biết vì sao, mình phải nhìn vào bên trong mô hình.

## 12 grid
- Bước đầu tiên: ảnh được cắt thành lưới điểm. Đây là ảnh 512 nhân 512 pixel.
- Encoder cắt ảnh thành lưới. Ở đây mình vẽ 12 nhân 12 cho dễ nhìn; mô hình thật dùng 64 nhân 64, tức là 4096 điểm.
- Mỗi điểm là một vector, mô tả mảng ảnh quanh nó: màu, cạnh, bề mặt. Không phải một pixel.
- Decoder vẽ lưới ngược lại thành ảnh. SCSA chỉ sửa ở giữa, trên lưới điểm này.

## 13 attn
- Vậy mỗi điểm đi tìm style thế nào? Đó là attention. Cứ hình dung nó như tra từ điển, nhưng mềm. Một điểm vách núi của ảnh hỏi: style nào hợp với tôi? Đó là query.
- Nó đem đi so với các điểm của tranh. Mỗi điểm có key để so, và value để lấy về. Đường càng dày thì càng giống.
- Độ giống được đổi thành trọng số: 35, 63, 1 và 1 phần trăm.
- Màu chảy về theo trọng số, rồi trộn lại.
- Để ý: điểm vách núi này giống dãy xa và trời hơn là vách núi của tranh, nên 99 phần trăm màu lấy từ sai vùng. Các số ở đây là minh hoạ.

## 14 softmax
- Bước cân đó làm bằng softmax. Điểm số độ giống: dãy xa khoảng 4,6, trời khoảng 4, vách núi và rừng chỉ khoảng 0,5.
- Softmax đổi điểm số thành phần trăm, cộng lại đủ 100: 35, 63, 1, 1.
- Điểm đang hỏi là vách núi, vậy mà dãy xa nhận tới 63 phần trăm. Tức là softmax chỉ nhìn độ giống, không hề nhìn nhãn vùng. Nhớ con số 63 này, lát nữa sẽ gặp lại.

## 15 ua
- Một điểm đã vậy, nếu tất cả các điểm cùng làm thì sao? Bài báo gọi khối này là Universal Attention, viết tắt UA. Bên trái là 144 điểm của ảnh, bên phải là 144 điểm của tranh.
- Mỗi điểm của ảnh nối tới những điểm tranh giống nó nhất. Đường đen là cùng vùng, đường hồng là sang vùng khác.
- Mỗi điểm nhìn tất cả, không ai hỏi điểm đó thuộc vùng nào. Với lưới thật 64 nhân 64, bảng so có tới 16 triệu ô.

## 16 uaf
- Cả quá trình này gói gọn trong một công thức. Không cần nhớ ký hiệu đâu, cứ hiểu như tra cứu: Q là câu hỏi, K là nhãn của từng ngăn, V là đồ trong ngăn.
- Q là điểm vách núi đang hỏi; K và V là các điểm của tranh.
- Bước một: so, ra độ giống.
- Bước hai: softmax chia thành phần trăm.
- Bước ba: trộn màu theo phần trăm đó. Thấy chưa, công thức không hề nhắc tới nhãn vùng, nên mới lấy sai vùng.

## 17 err1
- Giờ mình đo xem nó tô sai bao nhiêu. Chạy UA cho cả 144 điểm, mỗi ô là màu mà điểm đó lấy về.
- Ô phủ hồng là ô lấy style từ vùng khác. Trung bình 36 phần trăm trọng số đi sang vùng sai, và dồn vào vách núi.
- So với kết quả thật của SANet: đúng chỗ đó, vách núi mang màu trời.
- Đó là lỗi một: lấy style từ sai vùng.

## 18 err23
- Nhưng sai vùng chưa phải lỗi duy nhất. Lỗi hai là loang lổ. Ở dải trời của SANet, cùng là trời mà mỗi chỗ một màu. Còn với SCSA, cả vùng trời một tông.
- Lỗi ba là nhạt nhoà. Kể cả khi lấy đúng vùng, trộn mềm nhiều mảnh lại sẽ ra một màu đục, mất nét cọ.
- Hai lỗi này kéo ngược nhau: sửa lỗi hai cần các điểm trong vùng giống nhau hơn, sửa lỗi ba lại cần mỗi điểm giữ nét riêng. Vì vậy SCSA cần hai cách nhìn.

## 19 fixmap
- Gom lại, mỗi lỗi một cách sửa. Sai vùng thì sửa bằng luật cấm theo nhãn.
- Loang lổ thì sửa bằng SCA: cả vùng dùng chung một tông.
- Nhạt nhoà thì sửa bằng SSA: chỉ lấy một điểm, giữ nguyên nét cọ.
- Cả ba lỗi đều nằm trong attention gốc, và đó chính là ba thách thức SCSA giải quyết.

## 20 minute
- Trước khi vào chi tiết, mình tóm SCSA trong một phút. Khối attention chọn style theo kiểu trông giống, nên tô nhầm vùng.
- SCSA thêm bản đồ nhãn vào, để attention chỉ lấy style từ vùng cùng nhãn.
- Bên trong có hai cách nhìn. SCA nhìn cả vùng, lấy tông chung. SSA nhìn một điểm, lấy nét cọ. Tên gọi cũng kể đúng điều này: S là Semantic, nhãn vùng; C là Continuous, nhìn liền cả vùng; S là Sparse, chỉ một điểm; và A là Attention.

## 21 ch3
- Chặng hai trả lời: attention chọn style theo trông giống và không nhìn nhãn, nên sai vùng, loang lổ, nhạt nhoà. Sang chặng ba, phần trọng tâm: SCSA sửa thế nào?

## 22 pipe
- Mình bắt đầu từ sơ đồ toàn cảnh, vẽ theo SANet. Có bốn đầu vào: ảnh, bản đồ ảnh, tranh, bản đồ tranh. Encoder VGG biến cả bốn thành lưới điểm.
- Nhánh trên là SCA: hỏi bằng bản đồ, lấy tông chung của cả vùng.
- Nhánh dưới có hai bước: S-AdaIN đổi tông ảnh theo từng vùng, rồi SSA tìm một điểm giống nhất trong cùng vùng.
- Hai nhánh được trộn lại, cộng thêm bố cục của ảnh.
- Decoder vẽ ra kết quả, chính là SANet cộng SCSA.
- Nếu đổi sang StyTr2, hai đầu thành Transformer, còn phần giữa vẫn y nguyên.
- Đổi sang StyleID, hai đầu là Stable Diffusion, và SCSA nằm trong self-attention của U-Net.
- Tóm lại, hai đầu là của mô hình gốc, các khối ở giữa là SCSA.

## 23 sca
- Đi từng khối, bắt đầu với SCA. SCA khác UA ở hai chỗ. Chỗ thứ nhất: câu hỏi lấy từ bản đồ nhãn, không lấy từ ảnh.
- Bản đồ là mảng màu phẳng, nên mọi điểm vách núi hỏi gần như cùng một câu.
- Chỗ thứ hai: khác nhãn thì cấm. Trọng số chia đều cho mọi điểm vách núi của tranh.
- Kết quả là mỗi điểm vách núi nhận cùng một màu, là trung bình của vách núi trong tranh. Làm tương tự cho các vùng khác, mình được bức ghép bên phải.
- Liền mạch, đúng vùng, hết loang lổ. Nhưng cái giá là phẳng, mất nét cọ.

## 24 adain
- Nhánh dưới bắt đầu bằng S-AdaIN. Để hiểu nó, mình nhắc lại AdaIN. Tông của một ảnh tóm trong hai số: miu là màu trung bình, xích-ma là độ tương phản.
- Bức tranh cũng có miu và xích-ma riêng của nó.
- Bỏ miu, xích-ma của ảnh, khoác miu, xích-ma của tranh vào, cả ảnh ngả về tông của tranh.
- Nhưng chỉ có một cặp số cho cả ảnh, nên trời, vách núi, rừng đều bị kéo về cùng một tông.

## 25 sadain
- S-AdaIN sửa đúng chỗ đó. Đây là ảnh gốc.
- Với AdaIN cả ảnh, mọi vùng ngả chung một tông.
- Còn S-AdaIN tính riêng cho từng vùng nhãn: vách núi nhận tông xanh của vách núi trong tranh, dãy xa nhận tông hồng.
- Mục đích là để SSA so độ giống trên cùng một thang màu với tranh.

## 26 ssa
- Tông đã đúng vùng, giờ lấy nét cọ bằng SSA. SSA hỏi bằng ảnh đã qua S-AdaIN. Đây là một điểm vách núi đang hỏi.
- Khác nhãn thì cấm, chỉ còn lại vùng vách núi của tranh.
- Trong vùng đó, chỉ giữ đúng một điểm giống nhất. Còn một điểm thì trọng số là 100 phần trăm, tức là chép nguyên mảnh đó.
- Làm cho cả 144 điểm, mỗi ô là một mảnh tranh thật, giữ nguyên nét cọ.
- Hết nhạt nhoà. Ý tưởng này giống Style-Swap năm 2016, nhưng được khoá trong vùng ngữ nghĩa.

## 27 matrices
- Giờ mình đặt ba cách cạnh nhau bằng ma trận attention. Hàng là điểm của ảnh, cột là điểm của tranh, ô càng đậm thì trọng số càng lớn. UA dày đặc, và ô hồng là trọng số tràn sang vùng khác.
- SCA gạch bỏ các khối khác nhãn, phần còn lại đều nhau. Hết loang lổ.
- SSA giữ đúng một ô mỗi hàng, luôn nằm trong khối đúng. Hết nhạt nhoà.
- Cả buổi mà chỉ nhớ được một hình thì nhớ hình này.

## 28 maskf
- Ba ma trận khác nhau chỉ nhờ một thứ thêm vào công thức: mặt nạ M. M bằng 0 là được lấy, âm vô cùng là bị cấm.
- Vẫn là bốn con số độ giống cũ.
- Điểm đang hỏi là vách núi, nên ba vùng khác bị cộng âm vô cùng, kể cả dãy xa đang cao điểm nhất.
- Sau softmax, ô bị cấm còn 0 phần trăm. Vách núi chỉ có 1 phần trăm, nhưng còn lại một mình nên nhận trọn 100 phần trăm.
- SCA và SSA dùng chung công thức này, chỉ khác cách đặt M.

## 29 mix
- Có hai nhánh rồi, vậy trộn thế nào? Kết quả cuối trộn tông chung của SCA với nét cọ của SSA. Đây là SSA thuần: sắc nét, nhưng màu nhảy giữa các ô.
- Còn đây là SCA thuần: mỗi vùng một màu, đều nhưng phẳng.
- SANet trộn 0,7 phần SCA và 0,3 phần SSA: màu đều theo vùng, mà vẫn thấy vệt cọ.
- Và đây là kết quả thật của SANet cộng SCSA.
- Viết gọn lại: kết quả bằng alpha một nhân SCA, cộng alpha hai nhân SSA, cộng bố cục.

## 30 algo
- Gom tất cả thành thuật toán trên một trang. Bước một, encoder biến đầu vào thành lưới điểm. Bước hai, K-Means tạo mặt nạ nhãn từ hai bản đồ.
- Bước ba, SCA cho tông chung. Bước bốn, S-AdaIN đổi tông từng vùng. Bước năm, SSA cho nét cọ.
- Bước sáu, trộn lại, rồi decoder vẽ thành ảnh. Không vòng lặp, không train, chỉ một lượt chạy.
- Có điều: với lưới 64 nhân 64, mỗi bảng có gần 17 triệu ô, và SCSA tính đủ rồi mới cấm, nên tốn hơn mô hình gốc.
- Bước hai đến sáu là phần SCSA thêm vào.

## 31 plug
- Thuật toán này cắm vào ba mô hình thế nào? SANet là mạng CNN, ở giữa có một khối attention.
- SCSA thay đúng khối đó; encoder, decoder và trọng số gốc giữ nguyên.
- StyTr2 là Transformer: SCSA thay attention giữa ảnh và tranh trong Transformer decoder.
- StyleID dùng Stable Diffusion: SCSA thay self-attention của U-Net.
- Ba kiến trúc rất khác nhau, nhưng đều có một khối attention giữa ảnh và tranh. SCSA thay đúng khối đó, và không cần train lại.

## 32 train
- Một câu hỏi hay gặp: SCSA train thế nào? Câu trả lời là không train. Các mô hình nền đã được train sẵn trên MS-COCO và WikiArt, hoặc là Stable Diffusion có sẵn. SCSA không thêm tham số, không thêm loss.
- Điểm mới gồm SCA, SSA, S-AdaIN, khả năng cắm vào ba họ mô hình, và thước đo SSL.
- Cái mới nằm ở luật cấm theo nhãn, không nằm ở trọng số. Vì vậy thử trên mô hình có sẵn rất rẻ.

## 33 ch4
- Chặng ba trả lời: SCSA cấm vùng khác nhãn; SCA lấy tông chung, SSA lấy nét cọ. Chặng bốn hỏi: sửa được bao nhiêu, và còn kém ở đâu?

## 34 metrics
- Trước khi xem số, mình cần biết đo bằng gì. Có bốn thước đo. SSL, Semantic Style Loss: so style theo từng cặp vùng cùng nhãn. Thấp là tốt.
- FID: cả tập kết quả có trông giống tranh không. Thấp là tốt.
- CFSD: kết quả còn giữ bố cục của ảnh gốc không. Thấp là tốt.
- Và khảo sát người xem, 1200 phiếu. Cao là tốt.
- Có điều SSL do chính tác giả đề xuất, và đo đúng điều SCSA tối ưu. Nên phải nhìn thêm FID và CFSD.

## 35 sslx
- SSL là thước đo chính, nên mình nói kỹ một chút. Nó cắt kết quả và tranh theo bản đồ nhãn, rồi so từng cặp vùng: so trung bình miu và độ lệch chuẩn xích-ma của đặc trưng.
- Thực chất đây là loss style của AdaIN, chỉ khác là tính riêng trong từng vùng. Bài báo chỉ mô tả bằng lời, công thức này mình viết lại từ mô tả đó.
- Vì sao phải theo vùng? Mình thử minh hoạ trên bốn ảnh lúc nãy: nếu so cả bức, SANet cộng SCSA lại tệ nhất.
- Nhưng so từng vùng thì thứ hạng đảo ngược: SCSA được 21, ba cách kia từ 85 đến 95.
- Tức là lỗi tô nhầm vùng chỉ lộ ra khi so theo vùng. Nhưng SSL dùng chính bản đồ nhãn của SCSA, nên luôn phải đọc kèm FID và CFSD.

## 36 results
- Giờ xem ảnh kết quả trước. Đây là kết quả thật trong bài báo. Hàng đầu là cặp ảnh của mình: vách núi chuyển từ màu trời sang màu núi.
- Với StyTr2, ví dụ thác nước: dòng thác trắng và đá tối được giữ đúng.
- Với StyleID, ví dụ chân dung: áo, mặt, nền lấy nét từ đúng vùng.
- Để so cho công bằng, nhóm mình chạy lại cả ba mô hình trên cặp ảnh này. Hàng trên, mô hình gốc tô vách núi màu mây. Hàng dưới, khi cắm SCSA: trời kem, vách núi xanh, dãy xa hồng.

## 37 ssl
- Giờ đến số. SSL của mô hình gốc: SANet 1,66; StyTr2 1,98; StyleID 1,75.
- Cộng SCSA vào: 0,88; 1,22; 1,24. Lỗi style theo vùng giảm 47, 38 và 29 phần trăm.
- FID tốt hơn nhẹ ở cả ba. Riêng StyleID cộng SCSA giữ bố cục kém hơn, CFSD tăng từ 0,092 lên 0,118, đó là cái giá. Người xem chọn bản có SCSA từ 78 đến 84 phần trăm.

## 38 compare
- So với năm phương pháp semantic chuyên biệt thì sao? Xếp theo SSL, SANet cộng SCSA đứng đầu, 0,88.
- StyTr2 cộng SCSA thì tốt nhất cả bảng về FID và CFSD.
- GLStyleNet có SSL thứ hai, nhưng CFSD gấp khoảng bốn lần: đúng vùng mà vỡ bố cục. Vì vậy phải đọc nhiều thước đo cùng lúc.
- STROTSS phải tối ưu lại cho từng ảnh, trong khi SANet cộng SCSA chỉ chạy một lượt mà vẫn đứng đầu SSL.

## 39 ablation
- Mỗi khối góp bao nhiêu? Mình bỏ từng khối ra thử, trên StyleID. Đủ cả ba khối: 1,245.
- Bỏ SSA: 1,33, mất texture.
- Bỏ S-AdaIN: 1,76, tông từng vùng kém chính xác.
- Bỏ SCA: 2,30, gần gấp đôi, lệch màu giữa các vùng.
- Thiếu khối nào thì SSL cũng tăng. SCA lo tông chung, SSA lo nét cọ.

## 40 strengths
- Gom lại thành điểm mạnh. Một: không train, cắm là chạy.
- Hai: tổng quát cho cả CNN, Transformer và Diffusion.
- Ba: hai nhánh bổ trợ nhau, có hệ số để chỉnh tông và nét.
- Bốn: người xem đồng ý, chọn bản có SCSA trong 78 đến 84 phần trăm số cặp.
- Năm: dễ giải thích, nhìn ma trận attention là biết mỗi điểm lấy style từ đâu.

## 41 limits
- Giờ tới mặt còn lại: những gì SCSA chưa làm được. Một: phải có bản đồ nhãn, và nhãn hai bên phải khớp nhau.
- Hai: SSA chỉ lấy một điểm, nên một mảnh tranh có thể bị dùng lại nhiều lần. Trên lưới minh hoạ, có một mảnh bị dùng tới 19 lần.
- Thêm nữa: chỉ 91 bộ dữ liệu tự tuyển, thước SSL do tác giả tự đặt, chạy chậm và tốn bộ nhớ hơn. Và khi một vùng của ảnh không có vùng cùng nhãn bên tranh, bài báo không nói xử lý thế nào. Điểm này mình sẽ quay lại ở cuối.

## 42 ch5
- Chặng bốn trả lời: lỗi theo vùng giảm 29 đến 47 phần trăm, không cần train lại; đổi lại cần bản đồ nhãn và chạy chậm hơn. Sang chặng cuối: mang về gì, và đi tiếp đâu.

## 43 summary
- Nếu chỉ mang về một câu, thì đó là: chỉ lấy style từ vùng cùng nhãn.
- Đây cũng là câu trả lời cho câu hỏi đầu buổi: SANet tô vách núi sai màu vì attention không biết nhãn vùng, còn SCSA cấm điều đó.
- SCA lấy tông chung, SSA giữ nét cọ. Không train lại, mà lỗi theo vùng giảm 29 đến 47 phần trăm.

## 44 future
- Từ các hạn chế, mình mở ra hướng đi tiếp. Một: bản đồ nhãn đang vẽ tay. Hướng đi là dùng SAM 2 tự chia vùng, rồi ghép vùng với vùng bằng DINOv2 và CLIP.
- Hai: vùng không có cặp. Hướng đi là lùi mềm về style chung của cả tranh, tuỳ độ tin cậy của phép ghép.
- Ba: bản đồ chỉ cần sai một chút là vùng đó lấy style sai hẳn. Hướng đi là mặt nạ mềm, ghép không chắc thì tin ít, chứ không cấm hẳn.
- Bốn: tốn bộ nhớ. Hướng đi là tính riêng từng vùng.
- Năm: SSA top-1 dễ lặp texture. Hướng đi là top-k có nhiệt độ.
- Ba hướng đầu có chung một gốc là mặt nạ cứng, và đó chính là proposal của nhóm mình.

## 45 next
- Hướng thứ nhất thì đã có người làm rồi. Nhắc lại, SCSA cần bộ bốn đầu vào, trong đó có hai bản đồ người dùng phải vẽ.
- StyleGallery, ở CVPR 2026, chỉ cần ảnh và một hoặc nhiều tranh, không cần bản đồ.
- Nó tự chia vùng bằng K-Means trên đặc trưng của Stable Diffusion, ghép vùng theo độ giống, rồi tô theo từng vùng. Cũng không train.
- Đổi lại, mỗi ảnh mất khoảng 30 giây, và chính tác giả thừa nhận: cụm sai thì ảnh bị tô vỡ từng phần. Tức là StyleGallery vẫn dùng mặt nạ cứng, chỉ là theo cụm.

## 46 pfail
- Proposal của nhóm bắt đầu từ một lỗi mà nhóm tìm thấy. Mình quay lại ảnh Yosemite với bốn vùng: trời, vách núi, rừng, dãy xa.
- Giờ mình cắt bỏ phần trời của tranh. Tranh không còn vùng trời nữa. Điều này rất hay gặp với ảnh thật: ảnh có thứ mà tranh không vẽ.
- Lấy một điểm trời của ảnh. Vì tranh không còn trời, cả hàng attention bị cấm.
- Code gốc gán số âm lớn nhất thay cho âm vô cùng, nên softmax chia đều. Cả SCA và SSA trả về trung bình của cả tranh: không báo lỗi gì, nhưng không còn đúng vùng nữa.
- Tệ hơn ở S-AdaIN: code chia cho số điểm của vùng tranh, mà số điểm bằng 0, nên ra NaN, và NaN lan ra toàn ảnh. Nhóm đã đọc code gốc và chạy lại đúng công thức; chạy trên ảnh thật sẽ là bước đầu tiên của proposal.

## 47 psoft
- Vậy sửa thế nào? Đề xuất của nhóm mình là Soft-SCSA. SAM 2 tự chia vùng, ghép vùng với vùng bằng DINOv2 và CLIP, và mỗi vùng ảnh có một độ tin cậy c.
- Mình thay mặt nạ cứng bằng một prior pi. Với xác suất c, điểm ảnh tin vào phép ghép; với xác suất một trừ c, nó nhìn cả tranh. S-AdaIN dùng cùng trọng số, nên không bao giờ chia cho 0.
- Tính chất quan trọng nhất: c bằng 0 thì được đúng attention gốc, c bằng 1 thì được đúng SCSA. Hai cách là hai đầu của cùng một công thức.
- Mỗi vùng tự đứng ở một điểm trên thanh này. Rừng và vách núi ghép chắc nên gần SCSA. Trời không có cặp nên gần attention gốc. Các số ở đây là minh hoạ.
- Không còn hàng nào bị cấm hết, nên hết NaN, và vùng không có cặp tự lùi về style chung. Nói thật về độ mới: tự sinh mặt nạ đã có người làm, và cách cộng khối lượng theo vùng vào attention cũng đã có ở MAST năm 2026. Cái mới của nhóm là khối lượng lấy từ độ tin cậy ghép tự động, và phần không chắc thì lùi về style chung của tranh, chứ không giữ nguyên nội dung.

## 48 psg
- Cùng độ tin cậy này có đem sang StyleGallery được không? StyleGallery tự chia vùng, nhưng trong loss theo vùng nó xoá cứng mọi điểm khác cụm. Nó không có độ tin cậy, cũng không nói gì về cụm không có cặp. Trên bảng của SuRe, StyleGallery còn thua cả Attention Distillation không dùng vùng; trên bảng của chính tác giả thì ngược lại. Tức là mặt nạ cứng lúc giúp, lúc hại.
- Đây là hình gốc của StyleGallery: gom cụm, ghép cụm, rồi tối ưu ảnh theo từng cặp cụm.
- Đề xuất thứ hai của nhóm là Soft-SG: giữ nguyên phần gom cụm và ghép cụm, chỉ thay mục tiêu xoá cứng trong loss bằng một mục tiêu attention có cùng prior pi như Soft-SCSA.
- Hai đầu lại khớp: c bằng 0 thì đúng loss của Attention Distillation, c bằng 1 thì đúng loss của StyleGallery. Cụm ghép chắc học style theo vùng, cụm không chắc học style chung của cả tranh.
- Vậy là một module dùng được cho hai họ mô hình: SCSA và StyleGallery. Phần này cần GPU, khoảng 15 đến 20 giờ trên Colab.

## 49 ptest
- Làm sao biết mềm thật sự tốt hơn cứng? Thứ nhất, nhóm cắt tranh để vùng biến mất, nhờ vậy biết chắc vùng nào mất cặp. Có bốn mức lệch: 0, 25, 50 và 75 phần trăm.
- Thứ hai, làm nhiễu bản đồ tay: lệch biên, đổi nhãn từng mảng. Với StyleGallery thì làm hỏng cụm theo cùng cách.
- Nhóm so với mô hình gốc, SCSA với bản đồ tay, SCSA với vùng tự động, và SCSA lùi cứng về toàn cục.
- Thành công khi: nhãn khớp thì không kém bản đồ tay quá 10 phần trăm; lệch nhãn thì không hỏng; nhiễu tăng thì chất lượng tụt chậm hơn. Kế hoạch dự kiến trong 12 tuần.

## 50 end
- Vậy là hết rồi. Cảm ơn mọi người đã nghe.
