# Quản lý AI Agents tại nơi làm việc với Paperclip

![Quản lý AI Agents tại nơi làm việc với Paperclip](card-vi.svg)

> Nền tảng nguồn mở hàng đầu để tổ chức và vận hành các AI agents như một doanh nghiệp thực thụ.

**Paperclip là ứng dụng nguồn mở giúp bạn quản lý các tác nhân AI tại nơi làm việc với sơ đồ tổ chức, ngân sách và quản trị.**

## 🎯 Bạn sẽ làm ra được gì

Khởi chạy thành công giao diện Paperclip tại máy cục bộ để quản lý các tác nhân AI và tác vụ.

## Vấn đề nó giải quyết

Việc phối hợp nhiều AI agents thủ công gặp khó khăn trong việc phân công công việc, kiểm soát chi phí và duy trì bối cảnh. Thiếu cấu trúc doanh nghiệp khiến việc tự động hóa công việc chung trở nên rời rạc.

> 💡 **Hình dung đời thường:** Giống như việc bạn điều hành một công ty ảo, nơi các nhân viên AI có cấp bậc, ngân sách và công việc được giao rõ ràng.

## Ai nên xem

- Nhà phát triển muốn quản lý nhiều AI agents
- Quản lý dự án muốn tự động hóa quy trình công việc
- Người đam mê công nghệ AI muốn thử nghiệm tác nhân tự trị

## ⚠️ Lưu ý trước khi dùng

- Dự án đang trong giai đoạn phát triển nhanh
- Yêu cầu khóa API từ các nhà cung cấp AI như Anthropic hoặc OpenAI

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Node.js 24.11+**: Cần thiết để chạy các lệnh npx và gói ứng dụng.  
  <sub>Căn cứ: `README`</sub>
- [ ] **pnpm 9.15+**: Trình quản lý gói cho mã nguồn thủ công.  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Cài đặt và khởi chạy nhanh

**Mục đích:** Khởi động ứng dụng Paperclip trực tiếp từ npm mà không cần cấu hình thủ công phức tạp.

1. Mở terminal trên máy tính của bạn.
2. Chạy lệnh cài đặt và khởi chạy tự động.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
npx paperclipai@latest onboard --yes
```

✅ **Bạn sẽ thấy:** Quá trình onboard thiết lập cấu hình thành công trên hệ thống.

🩹 **Nếu không được:** Nếu gặp lỗi E404 do registry riêng, hãy chạy lệnh với registry công khai.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Khởi chạy phiên bản thử nghiệm độc lập

**Mục đích:** Sử dụng chế độ test-drive để kiểm tra nhanh với CEO agent được tích hợp sẵn.

1. Mở terminal.
2. Cung cấp khóa API Anthropic và chạy lệnh test-drive.

```bash
ANTHROPIC_API_KEY=... npx paperclipai test-drive
```

✅ **Bạn sẽ thấy:** Trình duyệt tự động mở sau khi thiết lập thành công.

<sub>Căn cứ: `README`</sub>

### Bước 3 · Cài đặt thủ công từ mã nguồn

**Mục đích:** Tải mã nguồn và chạy trực tiếp để phát triển hoặc tùy chỉnh sâu hơn.

1. Sao chép kho lưu trữ Git.
2. Cài đặt các gói phụ thuộc và chạy chế độ phát triển.

```bash
git clone https://github.com/paperclipai/paperclip.git
cd paperclip
pnpm install
pnpm dev
```

✅ **Bạn sẽ thấy:** Ứng dụng khởi động giao diện và API tại localhost:3100 với cơ sở dữ liệu nhúng.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Truy cập vào cổng 3100 trên trình duyệt để xem giao diện quản lý của Paperclip.

## 🩹 Lỗi thường gặp

| Hiện tượng | Cách xử lý | Căn cứ |
|---|---|---|
| Lỗi E404 cho gói paperclipai khi sử dụng registry npm riêng | Sử dụng cờ --registry để ép buộc dùng registry công khai của npm. | `README` |

## 🚀 Làm tiếp

- Khám phá sơ đồ tổ chức và thêm các agents mới
- Thiết lập ngân sách và quy trình phê duyệt
- Kết nối các dịch vụ bên ngoài

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Sơ đồ tổ chức**: Mỗi agent có vai trò, chức danh và người quản lý riêng trong một cấu trúc công ty thống nhất. _(Căn cứ: `README`)_
2. **Nhịp tim (Heartbeats)**: Agents thức dậy khi có công việc được giao, tin nhắn tiếp theo hoặc theo lịch trình đã cấu hình. _(Căn cứ: `README`)_
3. **Kiểm soát chi phí**: Theo dõi chi tiêu, nhận cảnh báo ngưỡng và tạm dừng công việc khi đạt giới hạn ngân sách. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **Paperclip Server** | Quản lý API, giao diện người dùng và cơ sở dữ liệu nhúng. | `README` |
| **AI Agents** | Thực thi các tác vụ được giao dựa trên ngữ cảnh và mục tiêu. | `README` |
| **Runner** | Thực thi mã và các tác vụ của agent một cách an toàn. | `README` |

## Học được gì từ thiết kế này

- Cách phối hợp nhiều AI agents theo cấu trúc doanh nghiệp
- Quản lý ngân sách và giới hạn chi phí cho các tác vụ tự động
- Cơ chế kiểm soát và phê duyệt các hoạt động của agent

## Từ khóa

- **Agent**: Tác nhân AI tự trị thực hiện các công việc được giao.
- **Heartbeat**: Nhịp đánh thức agent để kiểm tra công việc mới.

---

Nguồn dữ kiện: [paperclipai/paperclip](https://github.com/paperclipai/paperclip) · Giấy phép: MIT · 120.632 sao · Quét ngày 2026-12-09

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
