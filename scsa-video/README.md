# Video thuyết trình SCSA (lồng tiếng NamMinh)

Video dựng lại từ đúng các slide của `scsa-deck/`: mỗi bước, hoạt hình chạy xong thì hình đứng yên cho tới khi đọc hết lời của bước đó.

- `LOI_DOC.md`: lời đọc, mỗi gạch đầu dòng là một bước của slide (số gạch = số bước). Sửa ở đây.
- `MUC_LUC.txt`: mốc thời gian từng slide (dán vào mô tả YouTube làm chapter).
- `renders/SCSA_thuyet_trinh.mp4`: video xuất ra.
- `phat-am/`: file nghe thử A/B phát âm thuật ngữ (người dùng chọn A: giữ nguyên chữ tiếng Anh).

## Dựng lại sau khi sửa lời hoặc slide

```bash
cd ~/Desktop/SCSA
python3 scsa-deck/_build/build.py            # nếu có sửa slide
.venv/bin/python scsa-deck/_build/tts_video.py   # chỉ đọc lại các bước có lời thay đổi (cache theo nội dung)
.venv/bin/python scsa-deck/_build/build_video.py # kéo giãn timeline, ghép assets/narration.wav, viết index.html
cd scsa-video && npm run check && npx hyperframes@0.8.185 render --fps 24 -o renders/SCSA_thuyet_trinh.mp4
```

**Render:** dùng `--fps 24` và để số worker mặc định. Ở 30 fps, 4 worker cần khoảng 117 GB ảnh tạm, vượt dung lượng trống của máy; chạy 1 worker thì Chrome hay treo giữa chừng với video dài 32 phút. Tắt bản xem trước (`npx hyperframes@0.8.185 preview --stop`) trước khi render.

Giọng: edge-tts `vi-VN-NamMinhNeural` (gửi lời đọc lên dịch vụ đọc của Microsoft). Tham số nhịp trong `build_video.py`: `LEAD` 0,35 s trước khi đọc, `PAUSE` 0,65 s sau mỗi bước.
