# Quản lý và điều phối AI Agent tại nơi làm việc với Paperclip

![Quản lý và điều phối AI Agent tại nơi làm việc với Paperclip](card-vi.svg)

> Điều hành một công ty gồm nhiều AI agent với ngân sách, sơ đồ tổ chức và quy trình phê duyệt chặt chẽ.

**Paperclip là ứng dụng nguồn mở giúp tổ chức, phân quyền, giao việc và kiểm soát chi phí cho nhiều AI agent làm việc cùng nhau.**

## 🎯 Bạn sẽ làm ra được gì

Một phiên bản Paperclip tự lưu trữ cục bộ đang chạy với cơ sở dữ liệu PostgreSQL nhúng, sẵn sàng nhận và quản lý các AI agent.

## Vấn đề nó giải quyết

Khi sử dụng nhiều AI agent như Claude Code hay OpenClaw, các nhóm dễ gặp tình trạng agent tranh giành tác vụ, mất dấu phiên làm việc và khó kiểm soát chi phí API. Người dùng thiếu một hệ thống điều phối có sơ đồ tổ chức, hạn mức ngân sách và quy trình phê duyệt trước khi hành động.

> 💡 **Hình dung đời thường:** Paperclip giống như ban điều hành doanh nghiệp, phân chia phòng ban và giao thẻ ngân sách để các nhân viên AI làm việc trơn tru mà không sợ chi tiêu vượt định mức.

## Ai nên xem

- Nhà phát triển muốn kết nối nhiều AI agent vào chung một quy trình làm việc có tổ chức.
- Người quản lý cần theo dõi ngân sách chi tiêu API và thiết lập cổng phê duyệt cho AI.
- Cá nhân muốn xây dựng hệ thống tự động hóa công việc lặp lại qua lịch trình định kỳ.

## ⚠️ Lưu ý trước khi dùng

- Yêu cầu phiên bản Node.js tối thiểu là 24.11 trở lên.
- Đăng nhập gói thuê bao Claude và Codex trên máy cục bộ cần cài đặt thêm Python 3 và CLI tương ứng.
- Phát triển từ mã nguồn cần có Rust toolchain nếu muốn tự biên dịch Paperclip Runner.

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Node.js 24.11 trở lên**: Môi trường thực thi bắt buộc để chạy Paperclip CLI hoặc cài đặt thủ công.  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Chạy lệnh khởi tạo Paperclip

**Mục đích:** Tải gói từ npm và thiết lập cài đặt cục bộ ở chế độ local loopback nhanh chóng.

1. Mở ứng dụng terminal trên máy tính của bạn.
2. Chạy lệnh khởi tạo tự động của Paperclip.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
npx paperclipai@latest onboard --yes
```

🩹 **Nếu không được:** Nếu gặp lỗi E404 do registry npm riêng, hãy xem mục xử lý sự cố bên dưới.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Tùy chỉnh cấu hình nếu cần

**Mục đích:** Xem và chỉnh sửa các cài đặt của Paperclip sau khi đã hoàn tất onboard.

1. Chạy lệnh configure trong terminal để thay đổi các tham số hệ thống nếu muốn.

```bash
npx paperclipai configure
```

<sub>Căn cứ: `README`</sub>

### Bước 3 · Mở giao diện làm việc

**Mục đích:** Truy cập vào bảng điều khiển quản lý và kiểm tra hệ thống API.

1. Mở trình duyệt web và truy cập vào cổng dịch vụ cục bộ.

🔗 Mở địa chỉ: `http://localhost:3100`

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Giao diện và API sẵn sàng tại địa chỉ máy chủ cục bộ, cơ sở dữ liệu PostgreSQL nhúng được tạo tự động mà không cần cấu hình thêm.

## 🩹 Lỗi thường gặp

| Hiện tượng | Cách xử lý | Căn cứ |
|---|---|---|
| Lỗi E404 đối với paperclipai khi dùng private npm registry qua file ~/.npmrc | Kiểm tra bằng lệnh npm config get registry, sau đó thêm cờ ép buộc dùng registry công khai của npm khi chạy lệnh npx onboard --yes. | `README` |

## 🚀 Làm tiếp

- Chạy thử nghiệm một CEO agent độc lập với lệnh test-drive.
- Cấu hình chế độ bind qua mạng nội bộ bằng cờ --bind lan hoặc --bind tailnet.
- Kết nối các công cụ ngoài như GitHub, Notion, Railway hoặc máy chủ MCP.

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Xây dựng sơ đồ công ty**: Thiết lập các vai trò, cấp bậc báo cáo, mục tiêu và phạm vi ranh giới cho từng tổ chức trong cùng một triển khai. _(Căn cứ: `README`)_
2. **Giao việc và phân luồng tác vụ**: Tác vụ được gán cho agent hoặc con người với cơ chế khóa nguyên tử (atomic checkout), bảo đảm không có hai tác nhân cùng xử lý. _(Căn cứ: `README`)_
3. **Kích hoạt bằng nhịp tim (Heartbeats)**: Agent được đánh thức khi có việc phân công mới, tin nhắn phản hồi, hoặc định kỳ theo lịch trình tự động. _(Căn cứ: `README`)_
4. **Kiểm soát ngân sách và phê duyệt**: Theo dõi chi phí báo cáo, cảnh báo vượt ngưỡng, tự động dừng công việc và bắt buộc phê duyệt qua các cổng kiểm duyệt. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **Paperclip Server & CLI** | Máy chủ điều phối tiến trình, quản lý khóa tác vụ và phục vụ API giao tiếp. | `README` |
| **Embedded PostgreSQL** | Cơ sở dữ liệu nhúng lưu trữ tác vụ, bình luận, phân quyền và dữ liệu tổ chức. | `README` |
| **Agent Adapters & Connectors** | Cổng kết nối các mô hình agent (Claude Code, Codex, OpenClaw) và máy chủ MCP. | `README` |
| **Skill Studio** | Nơi quản lý, viết và nạp kỹ năng chia sẻ cho agent ngay trong thời gian chạy. | `README` |
| **Web Dashboard** | Giao diện web và thiết bị di động để giám sát, phân công và kiểm duyệt tác vụ. | `README` |

## Học được gì từ thiết kế này

- Khóa tác vụ nguyên tử (atomic task checkout) giúp loại bỏ xung đột khi nhiều agent cùng hoạt động.
- Tách biệt quyền truy cập của con người và quyền thực thi của agent qua cổng gateway có thể thu hồi.
- Kỹ thuật tiêm kỹ năng thời gian chạy (runtime skill injection) giúp agent học quy trình mà không cần tái huấn luyện.
- Lưu trữ ngữ cảnh bền vững (persistent context) giúp adapter khôi phục phiên làm việc qua nhiều lần chạy.

## Từ khóa

- **Heartbeat**: Tín hiệu đánh thức theo định kỳ hoặc sự kiện để agent kiểm tra và xử lý công việc được giao.
- **Atomic task checkout**: Cơ chế khóa bảo đảm một tác vụ chỉ có một bên tiếp nhận và xử lý tại một thời điểm.
- **MCP**: Model Context Protocol, giao thức tiêu chuẩn để kết nối công cụ và nguồn dữ liệu ngoài vào AI.

---

Nguồn dữ kiện: [paperclipai/paperclip](https://github.com/paperclipai/paperclip) · Giấy phép: MIT · 121.172 sao · Quét ngày 2026-12-12

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
