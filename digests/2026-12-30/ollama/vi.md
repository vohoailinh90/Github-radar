# Chạy mô hình ngôn ngữ lớn trên máy cá nhân với Ollama

![Chạy mô hình ngôn ngữ lớn trên máy cá nhân với Ollama](card-vi.svg)

> Tự chạy LLM cục bộ chỉ bằng một dòng lệnh trên máy tính của bạn.

**Công cụ mã nguồn mở giúp cài đặt, khởi chạy và quản lý các mô hình AI mã nguồn mở ngay trên máy tính hoặc cloud.**

## 🎯 Bạn sẽ làm ra được gì

Cài đặt thành công Ollama và trò chuyện trực tiếp với mô hình Gemma 4 trong terminal máy tính.

## Vấn đề nó giải quyết

Người dùng và lập trình viên muốn thử nghiệm AI cục bộ thường gặp khó khăn khi cài đặt thư viện phụ thuộc và cấu hình phần cứng phức tạp. Việc này khiến việc tích hợp mô hình vào ứng dụng hoặc giữ dữ liệu riêng tư trở nên tốn thời gian.

> 💡 **Hình dung đời thường:** Giống như phần mềm Docker nhưng chuyên dùng riêng để tải và khởi chạy mô hình AI bằng một lệnh duy nhất.

## Ai nên xem

- Lập trình viên muốn nhúng mô hình ngôn ngữ vào ứng dụng cục bộ qua REST API hoặc SDK
- Nhân viên văn phòng và người dùng cá nhân cần một trợ lý AI riêng tư trên máy tính
- Kỹ sư phần mềm muốn thử nghiệm các mô hình mở như Gemma, GLM, Qwen, DeepSeek

## ⚠️ Lưu ý trước khi dùng

- Cần đủ dung lượng ổ đĩa và RAM/GPU phù hợp với kích thước mô hình cần tải
- Tốc độ phản hồi phụ thuộc hoàn toàn vào cấu hình phần cứng của máy tính cá nhân

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Hệ điều hành**: macOS, Windows, hoặc Linux.  
  <sub>Căn cứ: `README`</sub>
- [ ] **Kết nối mạng**: Cần Internet để tải file cài đặt và mô hình từ kho thư viện.  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Cài đặt Ollama

**Mục đích:** Cài đặt ứng dụng Ollama vào máy tính để sẵn sàng chạy mô hình.

1. Mở terminal trên macOS hoặc Linux (trên Windows, có thể dùng PowerShell hoặc tải gói cài đặt thủ công).
2. Thực thi lệnh cài đặt tự động.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

🔗 Liên kết trong README: [ollama.com](https://ollama.com/install.sh)

<sub>Căn cứ: `README`</sub>

### Bước 2 · Khởi động Ollama

**Mục đích:** Kiểm tra cài đặt và khởi động giao diện điều khiển của Ollama.

1. Nhập lệnh `ollama` vào terminal.

```bash
ollama
```

✅ **Bạn sẽ thấy:** Bạn sẽ nhận được gợi ý chạy mô hình hoặc kết nối Ollama với các agent hiện có.

<sub>Căn cứ: `README`</sub>

### Bước 3 · Tải và trò chuyện với mô hình

**Mục đích:** Tải mô hình Gemma 4 về máy và bắt đầu phiên chat trực tiếp.

1. Gõ lệnh khởi chạy mô hình trong terminal và nhấn Enter.

```bash
ollama run gemma4
```

🔗 Liên kết trong README: [Gemma 4](https://ollama.com/library/gemma4)

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Gõ một câu hỏi bất kỳ trong phiên trò chuyện terminal của `ollama run gemma4` và nhận được phản hồi trực tiếp từ mô hình.

## 🚀 Làm tiếp

- Thử gọi mô hình qua REST API cổng 11434 với curl
- Tích hợp vào mã nguồn Python bằng thư viện `ollama-python` hoặc Node.js bằng `ollama-js`
- Khởi chạy các tích hợp như `ollama launch claude` hoặc `ollama launch openclaw`

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Nhận lệnh và quản lý mô hình**: CLI nhận yêu cầu từ người dùng, quản lý việc tải mô hình và cấu hình tài nguyên. _(Căn cứ: `cmd/cmd.go`)_
2. **Cung cấp REST API server**: Ollama chạy một máy chủ REST nội bộ để nhận các truy vấn chat và xử lý yêu cầu suy luận. _(Căn cứ: `server/`)_
3. **Tính toán và suy luận**: Backend sử dụng llama.cpp để nạp trọng số mô hình và thực thi suy luận trên phần cứng. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **Ollama CLI** | Giao diện dòng lệnh giúp người dùng tương tác, tải và chạy mô hình. | `cmd/` |
| **API Server** | Máy chủ REST nội bộ xử lý các endpoint trò chuyện và tích hợp ứng dụng bên ngoài. | `server/` |
| **llama.cpp backend** | Engine tính toán nền tảng đảm nhận việc thực thi mô hình LLM. | `README` |

## Học được gì từ thiết kế này

- Mô hình ngôn ngữ có thể được đóng gói và phục vụ dễ dàng qua API chuẩn REST
- Đơn giản hóa trải nghiệm người dùng giúp tiếp cận công nghệ AI phức tạp chỉ bằng một dòng lệnh CLI
- Tách biệt giữa giao diện điều khiển (Go) và engine suy luận tối ưu phần cứng (llama.cpp)

## Từ khóa

- **LLM**: Large Language Model - mô hình ngôn ngữ lớn được huấn luyện để hiểu và tạo văn bản tự nhiên.
- **REST API**: Giao diện lập trình ứng dụng cho phép gửi truy vấn và nhận phản hồi qua giao thức HTTP.

---

Nguồn dữ kiện: [ollama/ollama](https://github.com/ollama/ollama) · Giấy phép: MIT · 191.873 sao · Quét ngày 2026-12-30

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
