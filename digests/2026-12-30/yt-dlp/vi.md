# Tải và cập nhật yt-dlp qua dòng lệnh

![Tải và cập nhật yt-dlp qua dòng lệnh](card-vi.svg)

> Tải âm thanh và video từ hàng ngàn trang web chỉ bằng một công cụ dòng lệnh gọn nhẹ.

**yt-dlp là công cụ dòng lệnh bằng Python hỗ trợ tải âm thanh và video từ hàng ngàn trang web khác nhau.**

## 🎯 Bạn sẽ làm ra được gì

Cài đặt thành công yt-dlp trên máy, nắm vững cách tự động cập nhật và chuyển đổi giữa các kênh phát hành stable, nightly và master.

## Vấn đề nó giải quyết

Người dùng cần lưu trữ video hoặc âm thanh từ các trang web nhưng các trang thường xuyên thay đổi cơ chế tải khiến công cụ cũ bị hỏng. Việc thiếu cập nhật liên tục làm gián đoạn việc tải nội dung.

> 💡 **Hình dung đời thường:** Nó giống như một chiếc xe chuyên dụng liên tục được nâng cấp linh kiện định kỳ để chạy vừa mọi loại địa hình đường sá khác nhau.

## Ai nên xem

- Lập trình viên muốn tự động hóa việc tải và xử lý video hoặc audio
- Người dùng kỹ thuật cần tải nội dung media từ các trang web qua CLI
- Quản trị viên hệ thống cần công cụ lưu trữ nội dung số định kỳ

## ⚠️ Lưu ý trước khi dùng

- Bản stable có thể bị lỗi khi các trang web nguồn thay đổi cơ chế tải
- Bộ tự cập nhật bị giới hạn rate limit của GitHub REST API nếu dùng chung IP
- Các bản dựng nhị phân đóng gói PyInstaller chịu ràng buộc giấy phép GPLv3+

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Python**: Cần thiết nếu dùng bản zipimport hoặc cài đặt thông qua pip  
  <sub>Căn cứ: `README`</sub>
- [ ] **Hệ điều hành tương thích**: Windows (Win10+), MacOS (10.15+), hoặc Linux (glibc 2.17+ / musl 1.2+)  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Cài đặt gói phát triển yt-dlp

**Mục đích:** Cài đặt bản phát triển mới nhất của yt-dlp vào hệ thống qua trình quản lý pip.

1. Mở terminal trên máy tính.
2. Chạy lệnh cài đặt bản nightly phát triển từ PyPI.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
python -m pip install -U --pre "yt-dlp[pin,pin-curl-cffi]"
```

<sub>Căn cứ: `README`</sub>

### Bước 2 · Chuyển sang kênh phát hành master

**Mục đích:** Chuyển sang kênh master để nhận các bản vá và tính năng mới nhất sau mỗi push.

1. Chạy lệnh chuyển sang kênh master trực tiếp trong terminal.

```bash
yt-dlp --update-to master
```

<sub>Căn cứ: `README`</sub>

### Bước 3 · Kiểm tra tự cập nhật của tệp thực thi

**Mục đích:** Đảm bảo công cụ luôn ở phiên bản mới nhất trên kênh đang sử dụng.

1. Thực thi cờ cập nhật tổng quát trong terminal đối với bản binary.

```bash
yt-dlp -U
```

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Kiểm tra lệnh yt-dlp chạy thành công trong terminal và thực hiện cập nhật phiên bản không báo lỗi cú pháp. README trích đoạn tập trung vào cài đặt và cập nhật kênh phát hành.

## 🩹 Lỗi thường gặp

| Hiện tượng | Cách xử lý | Căn cứ |
|---|---|---|
| Gặp lỗi HTTP Error 403 khi yt-dlp kiểm tra cập nhật mới | Địa chỉ IP đã vượt quá giới hạn rate limit của GitHub REST API. Hãy đặt biến môi trường YTDLP_UPDATER_TOKEN hoặc dùng cờ --update-to CHANNEL@TAG để bỏ qua truy vấn API. | `README` |
| Xuất hiện thông báo cảnh báo phiên bản cũ hơn 90 ngày | Thêm cờ --no-update vào câu lệnh hoặc tệp cấu hình để tắt cảnh báo cập nhật. | `README` |
| Gặp sự cố khi dùng bản stable trước khi báo lỗi | Cài đặt hoặc cập nhật lên bản nightly trước khi gửi báo cáo lỗi. | `README` |

## 🚀 Làm tiếp

- Quay lại bản stable khi cần bằng lệnh yt-dlp --update-to stable
- Chuyển về phiên bản phát hành cụ thể bằng cờ --update-to [CHANNEL@]TAG

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Phân chia kênh phát hành**: Dự án duy trì ba kênh: stable (hàng tháng), nightly (mỗi đêm trước 0:00 UTC nếu có thay đổi) và master (sau mỗi push vào master). _(Căn cứ: `README`)_
2. **Cơ chế tự kiểm tra cập nhật**: Trình tự cập nhật gửi yêu cầu tới GitHub REST API để kiểm tra release tag mới trên kho lưu trữ tương ứng. _(Căn cứ: `README`)_
3. **Chuyển đổi phiên bản linh hoạt**: Người dùng có thể nâng cấp, hạ cấp hoặc chuyển kênh bản dựng bằng cú pháp chỉ định kênh và mã phiên bản. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **CLI Executable** | Tệp thực thi dòng lệnh đóng gói sẵn hoặc script zipimport hỗ trợ đa nền tảng | `README` |
| **Self-updater Engine** | Cơ chế kiểm tra, tải và ghi đè phiên bản mới dựa trên kênh đã chọn | `README` |
| **GitHub REST API** | Dịch vụ cung cấp thông tin phiên bản phát hành mới nhất cho trình cập nhật | `README` |

## Học được gì từ thiết kế này

- Cách quản lý đa kênh phát hành (stable, nightly, canary/master)
- Giải pháp tự cập nhật nhị phân thông qua REST API của GitHub
- Cách xử lý giới hạn tốc độ (rate limit) khi cập nhật công cụ nguồn mở

## Từ khóa

- **nightly**: Bản phát hành tạo tự động vào cuối ngày khi có commit mới, được khuyến nghị dùng thường xuyên
- **zipimport**: Cơ chế của Python cho phép nạp và thực thi trực tiếp mã nguồn từ một tệp nén zip
- **master channel**: Kênh cung cấp bản dựng canary cập nhật ngay sau mỗi commit đẩy lên nhánh master

---

Nguồn dữ kiện: [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) · Giấy phép: Unlicense · 219.423 sao · Quét ngày 2026-12-30

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
