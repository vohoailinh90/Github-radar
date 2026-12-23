# 麦田 (Maitian): Trợ lý tự động đăng bài đa nền tảng và quản lý dữ liệu

![麦田 (Maitian): Trợ lý tự động đăng bài đa nền tảng và quản lý dữ liệu](card-vi.svg)

> Đăng video lên 6-7 mạng xã hội chỉ trong một câu lệnh, dữ liệu tự động đồng bộ mỗi ngày.

**Maitian là bảng điều khiển tự động hóa truyền thông xã hội do AI điều khiển, giúp bạn quản lý đăng bài, theo dõi lưu lượng và kiểm tra dữ liệu.**

## 🎯 Bạn sẽ làm ra được gì

Cài đặt thành công Maitian trên máy tính, chạy thử chế độ demo, khởi động trình hướng dẫn cấu hình và sẵn sàng quản lý đăng bài đa nền tảng.

## Vấn đề nó giải quyết

Những người làm sáng tạo nội dung một mình thường mất rất nhiều thời gian để sao chép tiêu đề, mô tả và video lên nhiều nền tảng khác nhau. Việc theo dõi hiệu suất, số lượng người theo dõi và doanh thu từ từng nền tảng thủ công rất phức tạp và dễ sai sót. Thiếu một hệ thống trung tâm để kiểm soát lịch phát sóng và quản lý dữ liệu hiệu quả.

> 💡 **Hình dung đời thường:** Giống như một người quản lý kho trung tâm cho phép bạn chuyển hàng tới nhiều cửa hàng cùng một lúc và tự động tổng hợp báo cáo doanh thu mỗi tối.

## Ai nên xem

- Người sáng tạo nội dung trên nhiều nền tảng mạng xã hội
- Lập trình viên và nhà sáng tạo muốn tự động hóa quy trình xuất bản
- Người làm tiếp thị số cần theo dõi dữ liệu hiệu suất tập trung

## ⚠️ Lưu ý trước khi dùng

- Yêu cầu máy tính hoạt động thường xuyên để chạy tiến trình nền
- Một số nền tảng nội địa yêu cầu người dùng tự click nút đăng cuối cùng
- Phụ thuộc vào giao diện trang web của các nền tảng mạng xã hội

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Hệ điều hành macOS hoặc Windows**: Cần máy tính chạy thường xuyên để quản lý tác vụ  
  <sub>Căn cứ: `README`</sub>
- [ ] **Node.js từ phiên bản 22.5 trở lên**: Cần thiết vì dự án sử dụng node:sqlite tích hợp  
  <sub>Căn cứ: `README`</sub>
- [ ] **Trình duyệt Google Chrome**: Dùng để thao tác và đăng nhập các nền tảng  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Tải mã nguồn dự án

**Mục đích:** Lấy toàn bộ mã nguồn của Maitian từ GitHub về máy tính của bạn.

1. Mở terminal trên máy tính
2. Chạy lệnh clone kho lưu trữ và di chuyển vào thư mục dự án

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
git clone https://github.com/CzzzzzzJ/mdldm-maitian.git && cd mdldm-maitian
```

✅ **Bạn sẽ thấy:** Thư mục dự án được tải về và bạn đang ở trong thư mục `mdldm-maitian`.

🩹 **Nếu không được:** Đảm bảo đã cài đặt Git và kết nối internet ổn định.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Chạy thử nghiệm dữ liệu giả lập

**Mục đích:** Kiểm tra xem hệ thống hoạt động bình thường bằng cách xem giao diện demo.

1. Chạy lệnh demo trong terminal

```bash
node src/demo.mjs
```

🔗 Mở địa chỉ: `http://localhost:8788/?key=demo`

✅ **Bạn sẽ thấy:** Hiển thị liên kết truy cập giao diện demo tại localhost.

🩹 **Nếu không được:** Kiểm tra lại phiên bản Node.js đã đáp ứng yêu cầu chưa.

<sub>Căn cứ: `README`</sub>

### Bước 3 · Chạy hướng dẫn cài đặt cấu hình

**Mục đích:** Kiểm tra môi trường, tạo tệp config.json và thiết lập tự khởi động.

1. Chạy script khởi tạo cài đặt trong terminal

```bash
node src/init.mjs
```

✅ **Bạn sẽ thấy:** Trình hướng dẫn hoàn tất kiểm tra và tạo cấu hình.

🩹 **Nếu không được:** Đảm bảo các yêu cầu về phần mềm đã được cài đặt đầy đủ.

<sub>Căn cứ: `README`</sub>

### Bước 4 · Kiểm tra trạng thái đăng nhập

**Mục đích:** Xác thực trạng thái đăng nhập và trang tải lên của các nền tảng.

1. Chạy lệnh kiểm tra bác sĩ (doctor) của hub

```bash
node src/hub.mjs doctor
```

✅ **Bạn sẽ thấy:** Hiển thị trạng thái kết nối và đăng nhập của từng nền tảng.

🩹 **Nếu không được:** Đăng nhập lại vào các nền tảng thông qua Chrome chuyên dụng.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Mở trình duyệt truy cập địa chỉ do hướng dẫn cung cấp hoặc liên kết demo, thấy giao diện bảng điều khiển hiển thị đầy đủ thông tin.

## 🚀 Làm tiếp

- Cấu hình tính năng thông báo qua Feishu
- Kết nối widget trên điện thoại
- Trải nghiệm tính năng phân phối bài viết tự động

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Soạn thảo**: AI agent hỗ trợ viết nội dung và sinh gói dữ liệu xuất bản cho từng nền tảng. _(Căn cứ: `README`)_
2. **Lên lịch**: Đưa các bài viết vào kế hoạch phân phối chung để kiểm soát thời gian đăng. _(Căn cứ: `README`)_
3. **Tự động điền**: Hệ thống tự động mở trang tải lên trên trình duyệt và điền thông tin sẵn có. _(Căn cứ: `README`)_
4. **Thu thập dữ liệu**: Hệ thống tự động quét lượt xem, tương tác và số lượng người theo dõi mỗi ngày. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **Maitian Hub** | Trung tâm điều phối, lên lịch và quản lý tác vụ | `README` |
| **Chrome Extension** | Hỗ trợ tự động hóa thao tác trên trang tải lên các nền tảng | `README` |
| **Database** | Lưu trữ cấu hình, lịch sử và dữ liệu phân tích cục bộ | `README` |

## Học được gì từ thiết kế này

- Cách tự động hóa quy trình đăng bài lên mạng xã hội bằng công cụ mã nguồn mở
- Phương pháp xây dựng hệ thống thu thập dữ liệu phân tích nội dung tự động
- Tổ chức quy trình làm việc cá nhân tích hợp trợ lý AI

## Từ khóa

- **Agent**: Trợ lý trí tuệ nhân tạo hỗ trợ thực hiện các tác vụ tự động
- **Hub**: Thành phần cốt lõi điều phối lịch trình và dữ liệu trong hệ thống

---

Nguồn dữ kiện: [CzzzzzzJ/mdldm-maitian](https://github.com/CzzzzzzJ/mdldm-maitian) · Giấy phép: MIT · 3.095 sao · Quét ngày 2026-12-16

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
