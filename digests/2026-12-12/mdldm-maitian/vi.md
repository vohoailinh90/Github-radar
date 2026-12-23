# Maitian: Tự động hóa đăng bài đa nền tảng và đo lường số liệu

![Maitian: Tự động hóa đăng bài đa nền tảng và đo lường số liệu](card-vi.svg)

> Làm nội dung một nơi nhưng tự động điền 7 nền tảng và kéo số liệu về mỗi ngày?

**Maitian là bàn làm việc điều phối phát hành nội dung đa nền tảng điều khiển bởi Agent, tự động kiểm tra số liệu và báo cáo qua Feishu.**

## 🎯 Bạn sẽ làm ra được gì

Hệ thống Maitian chạy trên máy tính, giao diện dashboard hiển thị số liệu phân phối và công cụ tự động điền nội dung vào Chrome.

## Vấn đề nó giải quyết

Người sáng tạo nội dung một mình phải đăng tải trên 6-7 nền tảng với văn bản và ảnh bìa khác nhau. Sau khi đăng, việc theo dõi lượt xem, tương tác, tăng trưởng follower và doanh thu chuyển đổi rất tốn công sức.

> 💡 **Hình dung đời thường:** Giống như một người quản lý phân phối: nhận thành phẩm từ bạn, điền sẵn giấy tờ vào từng quầy giao dịch, chờ bạn ký duyệt rồi hàng ngày đi thu thập báo cáo bán hàng về.

## Ai nên xem

- Nhà sáng tạo nội dung cá nhân phải quản lý nhiều kênh mạng xã hội cùng lúc
- Lập trình viên muốn kết nối quy trình AI Agent vào việc phát hành video tự động
- Người làm nội dung muốn có dashboard theo dõi tương tác và doanh thu tập trung

## ⚠️ Lưu ý trước khi dùng

- Chỉ hỗ trợ một tài khoản cho mỗi nền tảng trên một Chrome profile duy nhất
- Yêu cầu giữ máy tính bật thường xuyên để chạy daemon và tác vụ định kỳ
- Bắt buộc Node.js ≥ 22.5 do phụ thuộc vào module node:sqlite tích hợp sẵn

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Hệ điều hành**: macOS hoặc Windows 10/11.  
  <sub>Căn cứ: `README`</sub>
- [ ] **Node.js**: Phiên bản Node.js ≥ 22.5 (sử dụng thư viện tích hợp sẵn node:sqlite).  
  <sub>Căn cứ: `README`</sub>
- [ ] **Google Chrome**: Trình duyệt Google Chrome đã cài đặt trên máy.  
  <sub>Căn cứ: `README`</sub>
- [ ] **Tùy chọn bổ sung**: NAS để lưu video thành phẩm, Feishu bot để nhận thông báo, cloudflared.  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Tải mã nguồn dự án

**Mục đích:** Lấy toàn bộ mã nguồn của Maitian về máy tính cục bộ.

1. Mở terminal trên máy tính.
2. Chạy lệnh git clone để tải repo và chuyển vào thư mục dự án.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
git clone https://github.com/CzzzzzzJ/mdldm-maitian.git && cd mdldm-maitian
```

🔗 Liên kết trong README: [github.com](https://github.com/CzzzzzzJ/mdldm-maitian.git)

✅ **Bạn sẽ thấy:** Thư mục mdldm-maitian được tạo và terminal trỏ vào trong thư mục này.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Chạy thử nghiệm giao diện với dữ liệu mẫu

**Mục đích:** Xem trước bảng điều khiển số liệu mẫu để kiểm tra môi trường Node.js.

1. Chạy lệnh khởi chạy demo trong terminal.
2. Mở trình duyệt truy cập vào địa chỉ demo được cung cấp.

```bash
node src/demo.mjs
```

🔗 Mở địa chỉ: `http://localhost:8788/?key=demo`

✅ **Bạn sẽ thấy:** Bảng điều khiển hiển thị giao diện với dữ liệu mẫu.

<sub>Căn cứ: `README`</sub>

### Bước 3 · Chạy thuật sĩ cài đặt cấu hình

**Mục đích:** Kiểm tra môi trường, tạo file config.json, cài tự khởi động và đăng nhập các nền tảng.

1. Chạy lệnh init trong terminal.
2. Trả lời các câu hỏi trong hướng dẫn, cài tiện ích mở rộng vào Chrome chuyên dụng và đăng nhập tài khoản.

```bash
node src/init.mjs
```

🔗 Mở địa chỉ: `http://127.0.0.1:8787/?key=`

✅ **Bạn sẽ thấy:** File config.json được tạo, dịch vụ tự khởi động được cấu hình và nhận đường dẫn truy cập dashboard.

<sub>Căn cứ: `README`</sub>

### Bước 4 · Kiểm tra trạng thái đăng nhập các nền tảng

**Mục đích:** Xác nhận trạng thái đăng nhập và khả năng truy cập trang tải lên mà không upload hay điền nội dung.

1. Chạy lệnh kiểm tra doctor trong terminal.

```bash
node src/hub.mjs doctor
```

✅ **Bạn sẽ thấy:** Báo cáo kiểm tra hiển thị trạng thái đăng nhập của từng nền tảng.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Mở trình duyệt truy cập địa chỉ kèm khóa truy cập do trình hướng dẫn init.mjs cung cấp ở bước cuối để thấy bảng điều khiển hoạt động bình thường.

## 🩹 Lỗi thường gặp

| Hiện tượng | Cách xử lý | Căn cứ |
|---|---|---|
| Bảng điều khiển trên Windows mở không lên sau khi cài đặt | Kiểm tra file data/daemon.log trong thư mục dự án và trạng thái tác vụ bắt đầu bằng MaitianDaemon- trong Task Scheduler. | `README` |
| Đổi đường dẫn Node.js bằng nvm làm tác vụ tự khởi động bị lỗi | Mở PowerShell nhận diện được node.exe mới và chạy lại script kích hoạt để cập nhật tác vụ. | `README` |
| Quá trình kiểm tra trùng lặp video gặp lỗi mạng hoặc trang bất thường | Hệ thống sẽ dừng ở trạng thái chờ xác nhận. Sau khi kiểm tra chắc chắn không trùng trên mạng, dùng lệnh hub run &lt;thư mục> --force để chạy tiếp. | `README` |

## 🚀 Làm tiếp

- Đăng ký các nội dung cũ đã phát hành bằng lệnh hub adopt để thu thập số liệu
- Cấu hình tiện ích Scriptable trên iOS để xem widget số liệu trên màn hình khoá

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Soạn thảo tài nguyên**: AI Agent phân tích video thành phẩm, viết tiêu đề, mô tả và tạo file publish.json theo từng nền tảng. _(Căn cứ: `README`)_
2. **Lên lịch và phân phối**: Maitian nạp dự án vào kế hoạch phân phát, điều khiển Chrome tự động điền form upload trên từng trang. _(Căn cứ: `README`)_
3. **Kiểm soát an toàn**: Nền tảng quốc tế tự bấm đăng, 4 nền tảng nội địa chỉ điền sẵn và dừng lại chờ bạn tự tay bấm nút xuất bản. _(Căn cứ: `README`)_
4. **Thu thập số liệu tự động**: Mỗi ngày hệ thống tự thu thập lượt xem, tương tác, lượng follower mới và đẩy báo cáo thẻ màu qua Feishu. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **Maitian Core (Hub)** | Lập kế hoạch, quản lý tiến trình phân phối, chống trùng lặp và thu thập số liệu định kỳ. | `README` |
| **Maitian Chrome Extension** | Mở trang đăng video, tải file media, điền nội dung và thiết lập lịch đăng trên trình duyệt. | `README` |
| **Data Dashboard** | Hiển thị lịch phát hành, phễu chuyển đổi doanh thu và biểu đồ phân tích lượt xem. | `README` |
| **Feishu Notifier** | Gửi thông báo thẻ màu về tiến độ đăng bài, trạng thái tài khoản và báo cáo định kỳ. | `README` |

## Học được gì từ thiết kế này

- Thiết kế Human-in-the-loop: tự động hoá khâu điền form nhưng để con người bấm xuất bản trên các kênh kiểm duyệt chặt
- Cơ chế lưu trữ phiên làm việc an toàn thông qua profile Chrome chuyên dụng thay vì lưu mật khẩu tài khoản
- Tách biệt module thu thập số liệu định kỳ và hiển thị widget qua API đọc số liệu tổng hợp

## Từ khóa

- **node:sqlite**: Module cơ sở dữ liệu SQLite được tích hợp sẵn từ phiên bản Node.js 22.5 trở lên.
- **Chrome Profile**: Thư mục lưu trạng thái người dùng, cookie và phiên đăng nhập của Google Chrome.
- **Feishu Webhook**: Đường dẫn HTTP nhận dữ liệu để bot Feishu tự động gửi tin nhắn thẻ thông báo vào nhóm.

---

Nguồn dữ kiện: [CzzzzzzJ/mdldm-maitian](https://github.com/CzzzzzzJ/mdldm-maitian) · Giấy phép: MIT · 2.946 sao · Quét ngày 2026-12-12

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
