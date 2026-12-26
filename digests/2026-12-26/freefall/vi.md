# Điều khiển máy tính bằng giọng nói với Freefall

![Điều khiển máy tính bằng giọng nói với Freefall](card-vi.svg)

> Trợ lý AI mã nguồn mở tự thao tác chuột và màn hình theo lệnh nói của bạn.

**Freefall là agent điều khiển màn hình và nhận lệnh giọng nói trên máy tính, tương thích với OpenAI, Anthropic, Google Gemini, OpenRouter hoặc mô hình chạy cục bộ.**

## 🎯 Bạn sẽ làm ra được gì

Cài đặt thành công ứng dụng trên macOS, kết nối mô hình AI và chạy thử lệnh điều khiển màn hình qua giọng nói hoặc văn bản ở chế độ an toàn.

## Vấn đề nó giải quyết

Người dùng thường mất nhiều thời gian thực hiện các tác vụ lặp đi lặp lại trên máy tính bằng chuột và phím. Các trợ lý AI thông thường chỉ tạo văn bản trò chuyện chứ không trực tiếp nhìn màn hình và bấm chuột thao tác thay bạn.

> 💡 **Hình dung đời thường:** Giống như bạn ngồi cạnh một trợ lý: bạn chỉ cần nói to việc cần làm, trợ lý sẽ nhìn vào màn hình và dùng chuột, bàn phím để thực hiện thay bạn.

## Ai nên xem

- Người dùng macOS muốn tự động hóa tác vụ trên màn hình bằng giọng nói thay vì bấm chuột thủ công.
- Lập trình viên muốn thử nghiệm công nghệ agent điều khiển máy tính (computer-use) đa mô hình.
- Người làm việc văn phòng cần công cụ hỗ trợ thao tác nhanh mà vẫn kiểm soát được tính minh bạch dữ liệu.

## ⚠️ Lưu ý trước khi dùng

- Chỉ hỗ trợ hệ điều hành macOS 14 trở lên trên máy Mac dùng chip Apple silicon; chip Intel không được hỗ trợ.
- Phiên bản dành cho Windows và Linux hiện mới chỉ ở giai đoạn thử nghiệm (preview).
- Bản cài đặt Mac chưa được ký số Apple Developer ID chính thức (ad-hoc signed).

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Máy Mac chạy macOS 14 trở lên**: Yêu cầu máy Mac chạy chip Apple silicon; chip Intel không được hỗ trợ.  
  <sub>Căn cứ: `README`</sub>
- [ ] **Khóa API mô hình hoặc tài khoản Ollama**: API key của OpenAI, Anthropic, Google Gemini, OpenRouter, hoặc chọn chế độ Demo (không cần key) hay Ollama trên máy.  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Cài đặt ứng dụng bằng một dòng lệnh

**Mục đích:** Tải và cài đặt tự động tệp ứng dụng sau khi đối chiếu mã băm SHA-256 an toàn mà không cần quyền sudo.

1. Mở ứng dụng Terminal trên macOS.
2. Chạy lệnh cài đặt tự động từ nguồn chính thức.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh
```

🔗 Liên kết trong README: [walidboulanouar.github.io](https://walidboulanouar.github.io/freefall/install.sh)

✅ **Bạn sẽ thấy:** Ứng dụng được cài đặt và tự động mở lên.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Cấu hình quyền và chọn mô hình AI

**Mục đích:** Cấp quyền truy cập màn hình, trợ năng, micro và thiết lập mô hình để ứng dụng có thể xử lý lệnh.

1. Trong cửa sổ mở lên, chọn nhà cung cấp mô hình và dán khóa API, hoặc chọn Demo (không cần key) hay Local (Ollama).
2. Đọc điều khoản gửi dữ liệu và chấp nhận.
3. Vào System Settings > Privacy & Security, bật ứng dụng tại Screen & System Audio Recording, Accessibility, và Microphone. Sau khi bật Screen Recording, chọn Quit & Reopen.

<sub>Căn cứ: `README`</sub>

### Bước 3 · Kiểm tra trạng thái sẵn sàng của ứng dụng

**Mục đích:** Đảm bảo các quyền hệ thống và thiết lập mô hình đã hợp lệ trước khi sử dụng.

1. Mở Terminal và đọc nội dung tệp kiểm tra trạng thái.

```bash
cat ~/Library/Application\ Support/Freefall/readiness.json   # an empty problems list when ready
```

✅ **Bạn sẽ thấy:** Danh sách problems rỗng khi hệ thống đã sẵn sàng.

🩹 **Nếu không được:** Nếu yêu cầu không thực hiện được, thẻ thông báo sẽ nêu rõ quyền còn thiếu và trang cài đặt cần mở.

<sub>Căn cứ: `README`</sub>

### Bước 4 · Ra lệnh thao tác ở chế độ chạy thử

**Mục đích:** Xác nhận trợ lý hiểu lệnh và hiển thị vị trí định bấm chuột mà không gây xáo trộn màn hình thực tế.

1. Giữ phím tắt nói (mặc định là ⌃Space) và nói yêu cầu, hoặc nhấn biểu tượng trên thanh menu bar để nhập lệnh chữ.
2. Quan sát các bước dự kiến thao tác được hiển thị trên màn hình thật ở chế độ dry run.

✅ **Bạn sẽ thấy:** Freefall lập kế hoạch các bước và hiển thị vị trí dự kiến thao tác mà không click chuột thật.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Nhấn giữ ⌃Space nói lệnh hoặc gõ lệnh từ thanh menu bar, Freefall hiển thị các bước dự định hành động trên màn hình mà không báo lỗi thiếu quyền.

## 🩹 Lỗi thường gặp

| Hiện tượng | Cách xử lý | Căn cứ |
|---|---|---|
| Mở tệp DMG bị macOS chặn và thông báo không thể kiểm tra ứng dụng. | Mở System Settings > Privacy & Security và bấm Open Anyway (hoặc trên macOS 14 nhấn chuột phải vào ứng dụng rồi chọn Open). | `README` |

## 🚀 Làm tiếp

- Thử nghiệm chuyển từ chế độ dry run sang thực thi trực tiếp (nhấn Esc hai lần trong 1 giây để dừng khẩn cấp).
- Kết nối mô hình mã nguồn mở chạy offline qua Ollama trên máy.

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Truyền trực tiếp hình ảnh và âm thanh**: Freefall truyền phát luồng màn hình và giọng nói của người dùng theo thời gian thực ngay khi bạn bắt đầu nói. _(Căn cứ: `README`)_
2. **Tách lớp quyết định nhanh**: Hệ thống chuyển các phán đoán tức thì cho một mô hình phản xạ nhanh, giúp giảm tải công việc cho mô hình lớn. _(Căn cứ: `README`)_
3. **Lập kế hoạch hành động**: Mô hình ngôn ngữ lớn tiếp nhận dữ liệu ngữ cảnh để phân tích giao diện và lên kế hoạch các thao tác cần thực hiện. _(Căn cứ: `README`)_
4. **Thực thi và cơ chế an toàn**: Tự động kích hoạt sự kiện chuột/phím theo kế hoạch; chạm chuột hoặc nhấn phím Esc hai lần sẽ lập tức dừng lại. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **Ứng dụng Desktop** | Giao diện desktop trên macOS, quản lý cấp quyền hệ thống và lắng nghe phím tắt điều khiển. | `README` |
| **Brain Service** | Dịch vụ nền xử lý logic AI, quản lý kết nối và điều phối giữa mô hình quyết định và mô hình lập kế hoạch. | `README` |
| **Decision Model** | Mô hình xử lý phán đoán nhanh để đưa ra các phản xạ thao tác tức thì. | `README` |
| **Planner Model** | Mô hình ngôn ngữ lớn (OpenAI, Claude, Gemini hoặc Ollama) chịu trách nhiệm lập kế hoạch các bước hành động. | `README` |

## Học được gì từ thiết kế này

- Mô hình kiến trúc kết hợp: dùng mô hình phản xạ nhanh đi kèm mô hình lớn lập kế hoạch để tối ưu độ trễ.
- Quy trình chạy thử an toàn (dry run) nhằm hiển thị các bước dự định trước khi cho AI thao tác thật.
- Cách quản lý và chẩn đoán quyền ứng dụng desktop trên hệ điều hành macOS qua tệp JSON readiness.

## Từ khóa

- **Dry run**: Chế độ chạy thử mô phỏng các bước thao tác dự kiến trên màn hình mà không thực sự nhấn chuột hay gõ phím.
- **Apple silicon**: Dòng vi xử lý kiến trúc ARM do Apple tự phát triển cho máy Mac (như M1, M2, M3, M4).

---

Nguồn dữ kiện: [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) · Giấy phép: MIT · 43.650 sao · Quét ngày 2026-12-26

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
