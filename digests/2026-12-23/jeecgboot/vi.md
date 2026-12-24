# Xây dựng hệ thống doanh nghiệp với JeecgBoot

![Xây dựng hệ thống doanh nghiệp với JeecgBoot](card-vi.svg)

> Nền tảng AI low-code miễn phí giúp tạo toàn bộ hệ thống chỉ bằng một câu nói!

**JeecgBoot là nền tảng AI low-code mã nguồn mở, tích hợp sẵn phân quyền, đa tenant, workflow, báo cáo và AI knowledge base.**

## 🎯 Bạn sẽ làm ra được gì

Khởi động thành công ứng dụng JeecgBoot qua Docker, truy cập được giao diện quản trị frontend và backend API.

## Vấn đề nó giải quyết

Viết code quản trị lặp đi lặp lại tốn nhiều thời gian và dễ thiếu sót các tính năng cốt lõi như phân quyền hay bảo mật. Đội ngũ phát triển thường mất hàng tuần chỉ để dựng khung dự án thay vì tập trung vào nghiệp vụ chính.

> 💡 **Hình dung đời thường:** Giống như việc thuê một đội thợ xây đã đúc sẵn toàn bộ móng, cột, tường và hệ thống điện nước cho ngôi nhà, bạn chỉ việc trang trí nội thất theo ý muốn.

## Ai nên xem

- Lập trình viên Java muốn tăng tốc phát triển dự án doanh nghiệp
- Đội ngũ phát triển cần nền tảng có sẵn phân quyền và workflow
- Doanh nghiệp muốn ứng dụng AI vào hệ thống quản lý nội bộ

## ⚠️ Lưu ý trước khi dùng

- Yêu cầu đội ngũ quen thuộc với hệ sinh thái Java và Spring Boot
- Cần cấu hình tài nguyên phần cứng đủ lớn khi chạy kèm các mô hình AI hoặc nhiều container Docker

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Docker**  
  <sub>Căn cứ: `README`</sub>
- [ ] **docker-compose**  
  <sub>Căn cứ: `README`</sub>
- [ ] **Maven**  
  <sub>Căn cứ: `README`</sub>
- [ ] **pnpm**: 10+ 版本以上  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Tải mã nguồn

**Mục đích:** Lấy toàn bộ mã nguồn dự án từ kho lưu trữ GitHub về máy.

1. Mở terminal và chạy lệnh clone repository.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
git clone https://github.com/jeecgboot/JeecgBoot.git
```

✅ **Bạn sẽ thấy:** Thư mục JeecgBoot được tải về máy.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Vào thư mục dự án

**Mục đích:** Di chuyển vào thư mục làm việc của dự án để thực hiện các lệnh tiếp theo.

1. Gõ lệnh chuyển thư mục trên terminal.

```bash
cd JeecgBoot
```

✅ **Bạn sẽ thấy:** Terminal chuyển vào đúng thư mục JeecgBoot.

<sub>Căn cứ: `README`</sub>

### Bước 3 · Khởi động Docker Compose

**Mục đích:** Chạy toàn bộ hệ thống bằng Docker.

1. Chạy script khởi động dành cho hệ điều hành tương ứng (Windows dùng file bat).

```bash
./start-docker-compose.sh
```

✅ **Bạn sẽ thấy:** Hệ thống khởi động thành công qua Docker.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Truy cập frontend và backend API với tài khoản admin / 123456.

## 🚀 Làm tiếp

- Khám phá Online 表单 để tạo bảng dữ liệu không cần code
- Cấu hình AI Skills để sinh code tự động

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **AI Sinh mã**: AI tạo cấu trúc bảng, mã nguồn frontend và backend dựa trên yêu cầu tự nhiên. _(Căn cứ: `README`)_
2. **Cấu hình Low-Code**: Quản lý form, quy trình và báo cáo trực tuyến trên giao diện mà không cần viết lại từ đầu. _(Căn cứ: `README`)_
3. **Nền tảng AI & RAG**: Tích hợp sẵn LLM, trợ lý chat, quy trình AI và cơ sở tri thức doanh nghiệp. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **Spring Boot** | Backend framework cốt lõi xử lý logic nghiệp vụ và API | `README` |
| **Vue3 Frontend** | Giao diện người dùng dựa trên Vue3, Vite và Ant Design Vue | `README` |
| **AI Application Platform** | Nền tảng tích hợp LLM, chatbot và RAG knowledge base | `README` |
| **Online Low-Code** | Công cụ cấu hình form, sinh mã và quản lý biểu mẫu | `README` |

## Học được gì từ thiết kế này

- Tách biệt rõ ràng giữa phần nền tảng dùng chung và phần nghiệp vụ tùy chỉnh
- Tận dụng AI để tự động hóa các tác vụ lặp đi lặp lại như tạo CRUD và SQL
- Kết hợp kiến trúc low-code với khả năng mở rộng bằng mã nguồn Java

## Từ khóa

- **Low-Code**: Phương pháp phát triển phần mềm giảm thiểu việc viết code thủ công bằng cách sử dụng giao diện cấu hình trực quan.
- **RAG**: Retrieval-Augmented Generation, kỹ thuật kết hợp mô hình ngôn ngữ lớn với cơ sở tri thức bên ngoài.
- **MCP**: Model Context Protocol, giao thức kết nối các công cụ và mô hình AI.

---

Nguồn dữ kiện: [jeecgboot/JeecgBoot](https://github.com/jeecgboot/JeecgBoot) · Giấy phép: Apache-2.0 · 48.857 sao · Quét ngày 2026-12-23

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
