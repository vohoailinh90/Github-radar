# ReelCue: Chấm điểm và lồng nhạc cho video bằng AI

![ReelCue: Chấm điểm và lồng nhạc cho video bằng AI](card-vi.svg)

> Tạo nhạc nền khớp khung hình video qua AI agent.

**Skill chấm điểm video miễn phí cho AI agent giúp lập kế hoạch theo hội thoại, đồng bộ hiệu ứng âm thanh và xuất ra Remotion.**

## 🎯 Bạn sẽ làm ra được gì

Cài đặt thành công ReelCue trên máy tính và sẵn sàng sử dụng AI agent để chấm điểm, lồng nhạc cho video cá nhân.

## Vấn đề nó giải quyết

Các trình tạo nhạc AI thông thường chỉ xuất ra một đoạn âm thanh stereo duy nhất mà không quan tâm đến nhịp cắt hình hay giọng nói trong video. Người làm video tốn rất nhiều thời gian thử lại hoặc phải làm lại từ đầu khi chỉ muốn chỉnh sửa vài giây. Điều này khiến việc đồng bộ âm thanh với hình ảnh trở nên thủ công và rất mất thời gian.

> 💡 **Hình dung đời thường:** Giống như việc bạn thuê một nhạc sĩ chuyên nghiệp xem từng phân cảnh video của bạn trước, sau đó tự tay phối lại âm thanh sao cho không lấn át tiếng nhân vật nói.

## Ai nên xem

- Nhà sáng tạo nội dung video
- Lập trình viên dùng AI agent
- Người dùng muốn tự động hóa âm thanh video

## ⚠️ Lưu ý trước khi dùng

- Yêu cầu biết sử dụng dòng lệnh terminal cơ bản
- Cần cài đặt sẵn FFmpeg trên hệ thống
- Hiệu năng phụ thuộc vào cấu hình máy cục bộ khi chạy tách giọng nói hoặc xử lý video

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Python 3.10+**: Cần thiết để chạy mã nguồn cục bộ và các script Python.  
  <sub>Căn cứ: `README`</sub>
- [ ] **FFmpeg và ffprobe**: Công cụ xử lý đa phương tiện. Trên Windows chạy lệnh winget install Gyan.FFmpeg  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Cài đặt qua git

**Mục đích:** Lấy mã nguồn dự án về máy tính để chuẩn bị chạy công cụ.

1. Mở terminal trên máy tính của bạn
2. Chạy lệnh sao chép kho lưu trữ git
3. Di chuyển vào thư mục dự án vừa tải về

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
git clone https://github.com/bmz404/ReelCue.git reelcue
cd reelcue
```

✅ **Bạn sẽ thấy:** Thư mục reelcue được tạo và bạn đã ở bên trong nó.

🩹 **Nếu không được:** Kiểm tra lại xem Git đã được cài đặt chưa.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Cài đặt gói phụ thuộc

**Mục đích:** Cài đặt các thư viện Python cần thiết cho ReelCue.

1. Chạy lệnh cài đặt các gói từ tệp requirements.txt trong terminal

```bash
python -m pip install -r requirements.txt
```

✅ **Bạn sẽ thấy:** Quá trình cài đặt hoàn tất không báo lỗi.

🩹 **Nếu không được:** Đảm bảo Python và pip đã được thêm vào biến môi trường hệ thống.

<sub>Căn cứ: `README`</sub>

### Bước 3 · Chạy kiểm tra hệ thống

**Mục đích:** Xác minh các công cụ như Python và FFmpeg đã sẵn sàng hoạt động.

1. Chạy script kiểm tra trong terminal

```bash
python scripts/doctor.py
```

✅ **Bạn sẽ thấy:** Hệ thống báo các thành phần đã sẵn sàng.

🩹 **Nếu không được:** Cài đặt thiếu FFmpeg hoặc Python phiên bản phù hợp.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Chạy thành công script kiểm tra hệ thống mà không gặp lỗi thiếu công cụ.

## 🚀 Làm tiếp

- Sử dụng AI agent đọc tệp SKILL.md để bắt đầu tạo nhạc cho video
- Thử nghiệm xuất file sang Remotion

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Phân tích video**: AI agent quan sát các nhịp cắt, cảnh quay và bảo vệ phần hội thoại gốc trước khi tạo nhạc. _(Căn cứ: `README`)_
2. **So sánh và chọn lựa**: Đề xuất các hướng âm nhạc phù hợp dựa trên các mẫu có sẵn hoặc tổng hợp mã nguồn. _(Căn cứ: `README`)_
3. **Xuất và đồng bộ**: Đồng bộ hiệu ứng âm thanh chính xác theo khung hình và hỗ trợ xuất file cho Remotion. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **ReelCue Skill** | Skill cốt lõi cho AI agent lên kịch bản âm thanh và gọi công cụ xử lý. | `README` |
| **Local Bridge** | Cầu nối cục bộ cho các công cụ agent và FFmpeg. | `README` |
| **FFmpeg** | Công cụ xử lý tệp đa phương tiện phía sau. | `README` |

## Học được gì từ thiết kế này

- Cách kết hợp AI agent với công cụ xử lý đa phương tiện cục bộ
- Tầm quan trọng của việc bảo vệ âm thanh hội thoại gốc trong chỉnh sửa video
- Quy trình làm nhạc nền không phụ thuộc vào một lần tạo duy nhất trên mây

## Từ khóa

- **Remotion**: Thư viện tạo video bằng React được ReelCue hỗ trợ xuất file.
- **FFmpeg**: Phần mềm mã nguồn mở xử lý video, âm thanh và các tệp đa phương tiện khác.

---

Nguồn dữ kiện: [bmz404/ReelCue](https://github.com/bmz404/ReelCue) · Giấy phép: MIT · 321 sao · Quét ngày 2027-01-02

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
