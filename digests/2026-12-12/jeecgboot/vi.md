# JeecgBoot: Nền tảng AI Low-Code nguồn mở cho doanh nghiệp

![JeecgBoot: Nền tảng AI Low-Code nguồn mở cho doanh nghiệp](card-vi.svg)

> Tự động hóa hệ thống quản trị với AI và nền tảng Low-Code doanh nghiệp mã nguồn mở.

**Nền tảng AI Low-Code nguồn mở cung cấp sẵn phân quyền, đa người thuê, quy trình duyệt BPM, báo cáo và trạm AI cho ứng dụng doanh nghiệp.**

## 🎯 Bạn sẽ làm ra được gì

Khởi chạy thành công JeecgBoot ở chế độ đơn thể trên máy cục bộ với đầy đủ frontend và backend sẵn sàng đăng nhập.

## Vấn đề nó giải quyết

Xây dựng hệ thống quản trị như OA, ERP, CRM thường tốn 80% công sức vào các tính năng lặp lại như phân quyền, phê duyệt và báo cáo. Dù dùng AI tạo CRUD từ đầu, việc bảo đảm an toàn dữ liệu và mở rộng mã nguồn dài hạn vẫn rất khó khăn.

> 💡 **Hình dung đời thường:** Thay vì xây nhà từ móng gạch thô, JeecgBoot dựng sẵn kết cấu khung dầm chịu lực và đường điện nước chuẩn, AI chỉ việc lắp ráp thêm nội thất theo yêu cầu của bạn.

## Ai nên xem

- Nhóm phát triển dự án doanh nghiệp (OA, ERP, CRM, MES) sử dụng hệ sinh thái Java và Vue3.
- Doanh nghiệp cần hệ thống có sẵn kiến trúc đa người thuê (multi-tenant) và phân quyền dữ liệu chi tiết.
- Lập trình viên muốn tận dụng AI để sinh mã nhưng vẫn cần toàn quyền kiểm soát và mở rộng mã nguồn.

## ⚠️ Lưu ý trước khi dùng

- Không phù hợp cho các sản phẩm C-End đơn thuần, landing page marketing hoặc công cụ trang đơn cực nhẹ.
- Yêu cầu cài đặt môi trường ban đầu gồm Docker, Maven, pnpm phiên bản 10+ và Node 20+.
- Được xây dựng chuyên biệt trên ngăn xếp Java và Vue3, không tối ưu cho các đội ngũ phát triển ngôn ngữ khác.

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Docker**: Môi trường chạy container cho các dịch vụ  
  <sub>Căn cứ: `README`</sub>
- [ ] **docker-compose**: Công cụ điều phối chạy nhiều container cùng lúc  
  <sub>Căn cứ: `README`</sub>
- [ ] **Maven**: Công cụ quản lý và build dự án Java  
  <sub>Căn cứ: `README`</sub>
- [ ] **pnpm**: Yêu cầu phiên bản 10+  
  <sub>Căn cứ: `README`</sub>
- [ ] **Node.js**: Yêu cầu phiên bản Node 20+ (20.19+ hoặc 22.12+)  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Tải mã nguồn dự án

**Mục đích:** Lấy toàn bộ mã nguồn JeecgBoot từ kho lưu trữ GitHub về máy.

1. Mở terminal trên máy và thực hiện lệnh sao chép mã nguồn.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
git clone https://github.com/jeecgboot/JeecgBoot.git
```

<sub>Căn cứ: `README`</sub>

### Bước 2 · Chuyển vào thư mục dự án

**Mục đích:** Định vị vị trí làm việc tới thư mục chứa các tệp khởi chạy hệ thống.

1. Nhập lệnh chuyển thư mục trong terminal.

```bash
cd JeecgBoot
```

<sub>Căn cứ: `README`</sub>

### Bước 3 · Khởi động hệ thống với Docker Compose

**Mục đích:** Tự động thiết lập và chạy hệ thống ở chế độ đơn thể.

1. Chạy tệp script khởi động trong terminal. Nếu dùng Windows, hãy chạy start-docker-compose.bat.

```bash
./start-docker-compose.sh
```

<sub>Căn cứ: `README`</sub>

### Bước 4 · Truy cập hệ thống trên trình duyệt

**Mục đích:** Kiểm tra hệ thống hoạt động và truy cập vào trang quản trị.

1. Mở trình duyệt web và nhập địa chỉ frontend.
2. Đăng nhập hệ thống bằng tài khoản mặc định.

🔗 Mở địa chỉ: `http://localhost`

✅ **Bạn sẽ thấy:** Hệ thống hiển thị trang đăng nhập và truy cập thành công bằng tài khoản admin / 123456.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Kiểm tra giao diện web tại cổng mặc định của máy chủ và xác nhận backend API hoạt động tại cổng 8080 qua tài liệu API doc.html.

## 🚀 Làm tiếp

- Cài đặt Jeecg Skills để dùng AI tạo mã nguồn và luồng BPM tự động
- Khám phá trung tâm AI để kết nối mô hình LLM và tạo cơ sở tri thức RAG

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Cung cấp hạ tầng doanh nghiệp sẵn có**: Nền tảng tích hợp sẵn mô hình RBAC, phân quyền nút bấm/dữ liệu/trường, đa người thuê, phê duyệt quy trình và báo cáo in ấn. _(Căn cứ: `README`)_
2. **Sinh mã và điều khiển bằng metadata**: Công cụ Online Form cho phép cấu hình CRUD không cần viết mã hoặc sinh mã nguồn chuẩn Java và Vue3 để phát triển tiếp. _(Căn cứ: `README`)_
3. **Kết hợp AI Skills qua ngôn ngữ tự nhiên**: Nhận lệnh từ các trợ lý AI để tự động tạo bảng cơ sở dữ liệu, dựng quy trình Flowable BPMN và thiết kế màn hình báo cáo. _(Căn cứ: `README`)_
4. **Tích hợp trạm ứng dụng AI toàn diện**: Cung cấp không gian quản lý mô hình (ChatGPT, DeepSeek, Ollama), điều phối AI Flow, kết nối cơ sở tri thức RAG và plugin MCP. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **jeecg-boot** | Backend Spring Boot 4 xử lý nghiệp vụ, bảo mật, dữ liệu MyBatis-Plus và hỗ trợ vi dịch vụ | `README` |
| **jeecgboot-vue3** | Frontend xây dựng trên Vue3, TypeScript, Vite và Ant Design Vue hỗ trợ kiểm soát quyền chi tiết | `README` |
| **Online Low-Code & Codegen** | Bộ công cụ thiết kế biểu mẫu online, sinh mã nguồn CRUD và dựng báo cáo trực quan | `README` |
| **AI Application Platform** | Mô-đun quản lý AI, điều phối quy trình prompt, trợ lý chat và cơ sở tri thức RAG | `README` |

## Học được gì từ thiết kế này

- Cách giảm thiểu chi phí token của AI bằng cách dựng sẵn khung nền tảng cho các tính năng dùng chung.
- Mô hình phối hợp giữa cấu hình Zero-Code trên giao diện và tự động sinh mã nguồn khi cần mở rộng.
- Cách tổ chức phân quyền hạt mịn đến từng nút bấm, trường biểu mẫu và hàng dữ liệu trong hệ thống lớn.

## Từ khóa

- **Low-Code**: Phương pháp phát triển phần mềm giúp giảm thiểu viết mã tay nhờ công cụ trực quan và tạo mã tự động.
- **BPM / BPMN**: Quản lý quy trình nghiệp vụ và chuẩn ký hiệu biểu diễn quy trình công việc trực quan.
- **RAG**: Kỹ thuật kết hợp truy xuất dữ liệu từ tài liệu tri thức với mô hình ngôn ngữ lớn để trả lời chính xác.
- **Multi-tenant**: Kiến trúc đa khách thuê, cho phép phục vụ nhiều tổ chức trên một phiên bản phần mềm nhưng dữ liệu được cô lập.

---

Nguồn dữ kiện: [jeecgboot/JeecgBoot](https://github.com/jeecgboot/JeecgBoot) · Giấy phép: Apache-2.0 · 48.780 sao · Quét ngày 2026-12-12

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
