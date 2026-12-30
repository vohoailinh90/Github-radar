# ARTEX: Hệ thống kiểm thử bảo mật tự động bằng AI

![ARTEX: Hệ thống kiểm thử bảo mật tự động bằng AI](card-vi.svg)

> Tự động hóa pentest an toàn ngay trên máy nội bộ với mô hình AI tùy chọn và bằng chứng rõ ràng.

**ARTEX là hệ thống pentest tự động mã nguồn mở dùng AI, self-hosted, hỗ trợ nhiều model LLM và cung cấp bằng chứng cho từng lỗ hổng tìm thấy.**

## 🎯 Bạn sẽ làm ra được gì

Hệ thống ARTEX hoạt động đầy đủ trên Docker với giao diện web quản lý tại cổng 8787, sẵn sàng nhận nhiệm vụ pentest.

## Vấn đề nó giải quyết

Các chuyên gia bảo mật và quản trị viên hệ thống thường tốn nhiều giờ rà soát lỗ hổng thủ công lặp đi lặp lại. Việc chạy công cụ pentest tự do tiềm ẩn nguy cơ mất an toàn dữ liệu và thiếu kiểm soát phạm vi tấn công.

> 💡 **Hình dung đời thường:** Giống như thuê một thanh tra an ninh tự động tuần tra toà nhà: thanh tra tự cầm chìa khóa thử các cánh cửa khả nghi trong vùng cho phép, ghi hình lại bằng chứng và chỉ báo cáo khi có vết nứt thực sự.

## Ai nên xem

- Kỹ sư bảo mật và chuyên gia pentest muốn tự động hóa quy trình rà soát lỗ hổng
- Đội ngũ Red Team cần công cụ rà soát độc lập, bảo mật và lưu trữ bằng chứng rõ ràng
- DevOps và quản trị viên hệ thống muốn tự kiểm tra định kỳ an toàn hệ thống nội bộ

## ⚠️ Lưu ý trước khi dùng

- Yêu cầu có sẵn API key từ dịch vụ LLM bên ngoài (Anthropic hoặc OpenAI) để vận hành tính năng AI
- Bắt buộc dùng overlay compose riêng trên Docker Desktop để tránh lỗi phân quyền thư mục
- Cần cài đặt PostgreSQL và plugin docker-buildx trước khi triển khai

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **PostgreSQL**: Cơ sở dữ liệu yêu cầu bởi hệ thống để lưu trữ thông tin  
  <sub>Căn cứ: `README`</sub>
- [ ] **LLM API Key**: Khóa ANTHROPIC_API_KEY hoặc OPENAI_API_KEY để phục vụ tính năng rà soát  
  <sub>Căn cứ: `README`</sub>
- [ ] **Docker & Docker Buildx**: Hỗ trợ BuildKit; cần thiết để build các image môi trường  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Tải mã nguồn từ kho lưu trữ

**Mục đích:** Lấy toàn bộ tệp cấu hình và mã nguồn ARTEX về máy

1. Mở terminal trên máy tính và chạy lệnh git clone
2. Di chuyển vào thư mục dự án vừa tải

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
git clone https://github.com/BaaRai/ARTEX.git
cd ARTEX
```

🔗 Liên kết trong README: [github.com](https://github.com/BaaRai/ARTEX.git)

<sub>Căn cứ: `README`</sub>

### Bước 2 · Tạo tệp cấu hình môi trường

**Mục đích:** Thiết lập mật khẩu PostgreSQL, token runner và khóa API mô hình ngôn ngữ

1. Sao chép tệp cấu hình mẫu sang tệp .env
2. Mở .env bằng trình soạn thảo và điền POSTGRES_PASSWORD, ARTEX_RUNNER_TOKEN, LLM key

```bash
cp .env.example .env
```

<sub>Căn cứ: `README`</sub>

### Bước 3 · Xây dựng các container chính

**Mục đích:** Biên dịch container giao diện điều khiển và container runner thực thi

1. Chạy lệnh build Docker Compose trong terminal

```bash
docker compose build artex artex-runner
```

🩹 **Nếu không được:** Cài đặt docker-buildx-plugin nếu gặp lỗi failed to parse platform do thiếu buildx

<sub>Căn cứ: `README`</sub>

### Bước 4 · Xây dựng các container phụ trợ build-only

**Mục đích:** Chuẩn bị trước worker và egress-proxy để runner khởi tạo riêng theo từng tác vụ

1. Chạy lệnh build với profile build-only

```bash
docker compose --profile build-only build artex-worker artex-egress-proxy
```

<sub>Căn cứ: `README`</sub>

### Bước 5 · Khởi chạy toàn bộ hệ thống

**Mục đích:** Chạy ngầm PostgreSQL, bảng điều khiển ARTEX và runner

1. Nếu dùng Linux native, chạy lệnh docker compose thông thường
2. Nếu dùng Docker Desktop (Windows/macOS), chạy kèm cờ -f docker-compose.desktop.yml

```bash
docker compose up -d
```

🩹 **Nếu không được:** Nếu chạy Docker Desktop bị crash-loop tự kiểm tra cách ly, khởi động lại cùng docker-compose.desktop.yml

<sub>Căn cứ: `README`</sub>

### Bước 6 · Lấy mã token thiết lập ban đầu

**Mục đích:** Tìm mã token dùng một lần để đăng ký tài khoản lần đầu qua giao diện web

1. Trích xuất dòng chứa Setup token từ nhật ký hoạt động của container artex

```bash
docker compose logs artex | grep "Setup token"
```

✅ **Bạn sẽ thấy:** Nhật ký hiển thị dòng chứa chuỗi Setup token

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Truy cập đường dẫn localhost:8787 trên trình duyệt web, nhập token tìm được tại trang /setup để hoàn tất cài đặt.

## 🩹 Lỗi thường gặp

| Hiện tượng | Cách xử lý | Căn cứ |
|---|---|---|
| Tác vụ pentest đầu tiên báo lỗi: No such image: artex-egress-proxy:local (#900) | Chạy lệnh docker compose --profile build-only build artex-worker artex-egress-proxy để dựng trước các image sandbox. | `README` |
| Container artex bị crash-loop với lỗi self-test failed ... Bash can create files in /app/data trên Windows/macOS | Sử dụng thêm file cấu hình docker-compose.desktop.yml: docker compose -f docker-compose.yml -f docker-compose.desktop.yml up -d. | `README` |
| Lệnh build dừng ở giai đoạn đầu tiên với lỗi failed to parse platform | Cài đặt Docker buildx plugin (docker-buildx-plugin hoặc brew install docker-buildx trên macOS). | `README` |

## 🚀 Làm tiếp

- Đặt ARTEX_BIND_ADDR=0.0.0.0 trong file .env nếu cần truy cập giao diện từ máy khác hoặc WSL
- Thử cài đặt tự động bằng tập lệnh ./install.sh nếu muốn trải nghiệm cài nhanh 1 chạm

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Điều phối trung tâm**: Bảng điều khiển ARTEX tiếp nhận yêu cầu từ người dùng, quản lý cấu hình và phân tích dữ liệu qua cơ sở dữ liệu PostgreSQL. _(Căn cứ: `README`)_
2. **Thực thi tác vụ cách ly**: Mô-đun artex-runner nhận lệnh từ bảng điều khiển và trực tiếp sinh ra các worker sandbox thông qua Docker socket cho mỗi nhiệm vụ pentest. _(Căn cứ: `README`)_
3. **Kiểm soát lưu lượng mạng**: Dịch vụ artex-egress-proxy giám sát và lọc lưu lượng mạng đi ra của các worker nhằm đảm bảo tác vụ không vượt phạm vi an toàn. _(Căn cứ: `README`)_
4. **Trích xuất bằng chứng**: Các công cụ tích hợp sẵn (nmap, nuclei, ffuf, sqlmap) quét hệ thống mục tiêu và trả về kết quả có bằng chứng thực tế cho người dùng. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **Bảng điều khiển (artex)** | Máy chủ web giao diện quản lý, xử lý xác thực và phân tích bảo mật | `README` |
| **Cơ sở dữ liệu (PostgreSQL)** | Lưu trữ dữ liệu quét, cấu hình người dùng và các khóa mật mã | `README` |
| **Trình điều phối (artex-runner)** | Tiếp nhận lệnh từ panel và gọi Docker socket để dựng worker chạy lệnh | `README` |
| **Môi trường thử nghiệm (artex-worker)** | Sandbox chứa bộ công cụ quét thực tế như nmap, nuclei, sqlmap | `README` |
| **Kiểm soát kết nối (artex-egress-proxy)** | Lọc và định tuyến lưu lượng kết nối ra ngoài từ các worker sandbox | `README` |

## Học được gì từ thiết kế này

- Cách quản lý vòng đời container sandbox độc lập theo từng tác vụ qua Docker socket
- Kỹ thuật kiểm soát quyền thực thi ngặt nghèo (privilege drop) để cô lập agent AI an toàn
- Thiết kế kiến trúc proxy egress nhằm hạn chế rò rỉ hoặc quét ngoài phạm vi cho phép

## Từ khóa

- **Egress Proxy**: Máy chủ trung gian kiểm soát và ghi nhận toàn bộ lưu lượng kết nối mạng đi ra ngoài từ sandbox.
- **Landlock**: Tính năng bảo mật của nhân Linux cho phép giới hạn quyền truy cập tài nguyên tệp cục bộ của tiến trình.
- **Build-only Service**: Dịch vụ Docker chỉ cần biên dịch thành image sẵn sàng, được runner gọi khởi tạo động khi cần chứ không chạy thường trực.

---

Nguồn dữ kiện: [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) · Giấy phép: AGPL-3.0 · 58.264 sao · Quét ngày 2026-12-30

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
