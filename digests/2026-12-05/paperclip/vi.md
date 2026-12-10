# Paperclip: Quản lý và điều phối AI Agent trong công việc

![Paperclip: Quản lý và điều phối AI Agent trong công việc](card-vi.svg)

> Biến các AI agent thành một công ty thực thụ với sơ đồ tổ chức, ngân sách và phân quyền rõ ràng.

**Ứng dụng mã nguồn mở quản lý, điều phối agent với sơ đồ tổ chức, phê duyệt, kiểm soát ngân sách và kết nối công cụ.**

## 🎯 Bạn sẽ làm ra được gì

Khởi chạy thành công Paperclip trên máy, giao diện UI và API sẵn sàng tại cổng 3100 với cơ sở dữ liệu PostgreSQL nhúng tự động.

## Vấn đề nó giải quyết

Nhiều người dùng agent riêng lẻ nhưng gặp khó khăn khi phối hợp nhiều agent cùng lúc. Việc theo dõi chi phí, ngăn chặn agent trùng việc, giữ ngữ cảnh tác vụ và kiểm soát quyền truy cập công cụ thường thiếu quy chuẩn tập trung.

> 💡 **Hình dung đời thường:** Tương tự như ban giám đốc công ty phân chia việc, ngân sách và quyền hạn cụ thể cho từng nhân viên để tránh dẫm chân lên nhau.

## Ai nên xem

- Kỹ sư AI và lập trình viên muốn điều phối nhiều agent cùng xử lý dự án có quy trình
- Quản lý nhóm cần theo dõi ngân sách chi tiêu token và thiết lập phê duyệt hành động cho agent
- Người muốn tự động hóa công việc lặp lại qua lịch trình định kỳ (Routines)

## ⚠️ Lưu ý trước khi dùng

- Yêu cầu Node.js phiên bản 24.11 trở lên để chạy CLI và server
- Đăng nhập tài khoản Claude hoặc Codex cục bộ cần có Python 3 và CLI nhà cung cấp
- Build mã nguồn Paperclip Runner yêu cầu Rust toolchain hoặc file binary tương thích có sẵn

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Node.js**: Phiên bản 24.11 hoặc mới hơn  
  <sub>Căn cứ: `README`</sub>
- [ ] **pnpm**: Phiên bản 9.15+ khi chạy thủ công từ mã nguồn  
  <sub>Căn cứ: `README`</sub>
- [ ] **Python 3 và provider CLI**: Cần thiết nếu dùng đăng nhập tài khoản Claude hoặc Codex cục bộ  
  <sub>Căn cứ: `README`</sub>
- [ ] **Rust toolchain**: Cần cho build mã nguồn Paperclip Runner, hoặc đặt biến PAPERCLIP_RUNNER_BINARY  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Cài đặt và cấu hình nhanh bằng npx

**Mục đích:** Khởi động phiên bản Paperclip cục bộ từ bộ nhớ cache npm ở chế độ trusted local loopback.

1. Mở terminal trên máy tính.
2. Chạy lệnh npx để bắt đầu quá trình onboarding tự động.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
npx paperclipai@latest onboard --yes
```

🔗 Liên kết trong README: [guided quickstart](https://docs.paperclip.ing/guides/getting-started/five-minute-path/)

🩹 **Nếu không được:** Nếu gặp lỗi E404 do registry riêng, kiểm tra bằng lệnh npm config get registry.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Xử lý lỗi private npm registry nếu có

**Mục đích:** Ép npx tải gói paperclipai từ npm registry công khai thay vì registry nội bộ.

1. Kiểm tra cấu hình registry hiện tại trong terminal.
2. Chạy lệnh cài đặt có chỉ định trực tiếp địa chỉ registry công khai.

```bash
npm config get registry
npx --registry https://registry.npmjs.org paperclipai@latest onboard --yes
```

🔗 Liên kết trong README: [registry.npmjs.org](https://registry.npmjs.org)

<sub>Căn cứ: `README`</sub>

### Bước 3 · Khởi chạy thủ công từ mã nguồn (cách thay thế)

**Mục đích:** Tải mã nguồn dự án về máy và chạy môi trường dev tự động kèm PostgreSQL nhúng.

1. Clone mã nguồn từ GitHub về máy.
2. Cài đặt gói phụ thuộc và khởi động server phát triển.

```bash
git clone https://github.com/paperclipai/paperclip.git
cd paperclip
pnpm install
pnpm dev
```

🔗 Liên kết trong README: [github.com](https://github.com/paperclipai/paperclip.git)

✅ **Bạn sẽ thấy:** Khởi động UI và API tại cổng 3100 với cơ sở dữ liệu PostgreSQL nhúng tự động.

<sub>Căn cứ: `README`</sub>

### Bước 4 · Truy cập giao diện quản trị Paperclip

**Mục đích:** Kiểm tra hệ thống quản lý agent hoạt động trên trình duyệt web.

1. Mở trình duyệt web và truy cập địa chỉ máy chủ cục bộ.

🔗 Mở địa chỉ: `http://localhost:3100`

✅ **Bạn sẽ thấy:** Giao diện Paperclip hiển thị sẵn sàng kết nối và phân bổ công việc cho agent.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Giao diện UI và API phản hồi tại cổng 3100 với cơ sở dữ liệu PostgreSQL nhúng được tạo tự động mà không cần cài đặt thêm.

## 🩹 Lỗi thường gặp

| Hiện tượng | Cách xử lý | Căn cứ |
|---|---|---|
| Lỗi E404 cho gói paperclipai khi dùng private npm registry qua file .npmrc toàn cục | Dùng cờ --registry ép npx tải từ npm registry công khai thay vì registry nội bộ khi chạy onboard. | `README` |

## 🚀 Làm tiếp

- Chạy thử npx paperclipai test-drive với API key để kiểm tra phiên làm việc độc lập có sẵn CEO agent
- Dùng npx paperclipai configure để chỉnh sửa các thiết lập của instance
- Kết nối các công cụ như GitHub, Notion hoặc máy chủ MCP trong phần Apps & Connections

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Tổ chức sơ đồ nhân sự**: Thiết lập cơ cấu phòng ban, sơ đồ báo cáo (Org Chart), vai trò và nhiệm vụ cho từng agent hoặc con người trong tổ chức. _(Căn cứ: `README`)_
2. **Phân chia và khóa tác vụ**: Áp dụng cơ chế Atomic task checkout với một người nhận việc duy nhất và khóa thực thi để ngăn các lượt chạy tranh chấp. _(Căn cứ: `README`)_
3. **Kích hoạt bằng Heartbeats**: Agent được đánh thức khi có công việc mới, tin nhắn phản hồi, hoặc theo lịch trình Heartbeat và thói quen định kỳ (Routines). _(Căn cứ: `README`)_
4. **Quản lý ngân sách và phê duyệt**: Theo dõi chi tiêu theo công ty, agent hoặc dự án, kích hoạt cảnh báo ngưỡng chi phí và tạm dừng tác vụ khi vượt hạn mức. _(Căn cứ: `README`)_
5. **Cổng kết nối an toàn**: Tích hợp công cụ qua MCP hoặc dịch vụ ngoài, phân quyền thao tác theo 3 mức: Cho phép (Allowed), Hỏi trước (Ask first), hoặc Tắt (Off). _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **Paperclip UI & API** | Cung cấp giao diện web và cổng API quản lý điều phối chạy tại cổng 3100 | `README` |
| **Embedded PostgreSQL** | Cơ sở dữ liệu nhúng tự động lưu trữ tác vụ, ngữ cảnh, tài liệu và cấu hình | `README` |
| **Paperclip Runner** | Thành phần native bằng Rust thực thi các tác vụ và điều phối môi trường chạy của agent | `README` |
| **Connectors & MCP Gateway** | Kết nối và kiểm soát quyền truy cập tới các dịch vụ như GitHub, Notion, Railway hoặc MCP | `README` |

## Học được gì từ thiết kế này

- Cơ chế Atomic task checkout ngăn chặn tình trạng nhiều agent tranh chấp cùng một công việc
- Mô hình phân quyền tách biệt giữa người dùng, agent và quyền thực thi công cụ (Allowed / Ask first / Off)
- Tiêm kỹ năng lúc chạy (Runtime skill injection) giúp agent nắm bắt quy trình mà không cần huấn luyện lại
- Kiểm soát chi phí đa tầng theo tổ chức, dự án và từng agent để hạn chế vượt ngân sách

## Từ khóa

- **Heartbeat**: Tín hiệu định kỳ đánh thức agent để kiểm tra công việc được giao hoặc tiếp nhận chỉ thị mới
- **Atomic task checkout**: Cơ chế khóa thực thi đảm bảo chỉ một agent duy nhất nhận và xử lý tác vụ tại một thời điểm
- **MCP**: Model Context Protocol - chuẩn kết nối cho phép agent tương tác với dữ liệu và công cụ bên ngoài

---

Nguồn dữ kiện: [paperclipai/paperclip](https://github.com/paperclipai/paperclip) · Giấy phép: MIT · 119.592 sao · Quét ngày 2026-12-05

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
