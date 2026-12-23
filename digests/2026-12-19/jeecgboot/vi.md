# JeecgBoot - Nền tảng AI Low-Code nguồn mở

![JeecgBoot - Nền tảng AI Low-Code nguồn mở](card-vi.svg)

> Xây dựng hệ thống doanh nghiệp phức tạp bằng AI và Low-Code một cách nhanh chóng!

**Một nền tảng AI low-code miễn phí và mã nguồn mở với khả năng quản lý quyền, đa thuê dụng, AI knowledge base và sinh mã nguồn tự động.**

## 🎯 Bạn sẽ làm ra được gì

Bạn sẽ có một hệ thống JeecgBoot chạy trên Docker với giao diện trang chủ frontend và API backend sẵn sàng hoạt động.

## Vấn đề nó giải quyết

Phát triển các hệ thống kinh doanh doanh nghiệp từ đầu thường tốn nhiều thời gian cho các tính năng lặp đi lặp lại như quản lý phân quyền, đa thuê dụng và quy trình làm việc. Các nhà phát triển và doanh nghiệp thiếu một cơ sở mã nguồn mở mạnh mẽ kết hợp AI để tự động hóa phần CRUD trong khi vẫn giữ khả năng mở rộng mã nguồn Java.

> 💡 **Hình dung đời thường:** Giống như việc xây nhà bằng một bộ khung bê tông cốt thép có sẵn hệ thống điện nước, bạn chỉ cần trang trí và thiết kế các phòng khác biệt thay vì trộn hồ từ đầu.

## Ai nên xem

- Nhà phát triển Java
- Doanh nghiệp xây dựng hệ thống ERP/OA
- Kỹ sư AI ứng dụng

## ⚠️ Lưu ý trước khi dùng

- Yêu cầu cấu hình Docker và các công cụ đi kèm
- Cần hiểu biết về Java và hệ sinh thái Spring Boot để mở rộng sâu

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Docker**  
  <sub>Căn cứ: `README`</sub>
- [ ] **docker-compose**  
  <sub>Căn cứ: `README`</sub>
- [ ] **Maven**  
  <sub>Căn cứ: `README`</sub>
- [ ] **pnpm**  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Clone kho lưu trữ

**Mục đích:** Lấy mã nguồn dự án JeecgBoot từ GitHub về máy cục bộ.

1. Mở terminal và chạy lệnh clone kho lưu trữ.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
git clone https://github.com/jeecgboot/JeecgBoot.git
```

✅ **Bạn sẽ thấy:** Thư mục JeecgBoot được tải xuống thành công.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Di chuyển vào thư mục

**Mục đích:** Chuyển hướng terminal vào thư mục dự án để thực hiện các bước tiếp theo.

1. Chạy lệnh cd để vào thư mục dự án.

```bash
cd JeecgBoot
```

✅ **Bạn sẽ thấy:** Terminal đang ở thư mục JeecgBoot.

<sub>Căn cứ: `README`</sub>

### Bước 3 · Khởi động Docker Compose

**Mục đích:** Khởi chạy toàn bộ hệ thống bằng Docker.

1. Chạy script khởi động tương ứng với hệ điều hành của bạn.

```bash
./start-docker-compose.sh
```

✅ **Bạn sẽ thấy:** Các container Docker khởi động hoàn tất.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Truy cập frontend tại localhost và backend API tại localhost:8080/jeecg-boot với tài khoản admin / 123456.

## 🚀 Làm tiếp

- Khám phá tài liệu phát triển
- Thử nghiệm tính năng AI Skills và sinh mã nguồn

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **AI Skills và Low-Code**: Sử dụng ngôn ngữ tự nhiên để AI tự động tạo bảng, mã CRUD và phân quyền. _(Căn cứ: `README`)_
2. **Cơ sở hạ tầng doanh nghiệp**: Cung cấp sẵn các module phân quyền RBAC, đa thuê dụng, workflow và báo cáo. _(Căn cứ: `README`)_
3. **Nền tảng AI tích hợp**: Hỗ trợ RAG, trợ lý chat AI, quản lý mô hình và kiến trúc luồng công việc. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **AI Application Platform** | Nền tảng ứng dụng AI, quản lý mô hình và chatbot | `README` |
| **Code Generator** | Trình sinh mã nguồn tự động cho frontend và backend | `README` |
| **Online Development** | Phát triển low-code trực tuyến với Online Form và Report | `README` |
| **System Management** | Quản lý hệ thống, phân quyền, người dùng và đa thuê dụng | `README` |

## Học được gì từ thiết kế này

- Cách kết hợp AI với các nền tảng low-code doanh nghiệp
- Kiến trúc phân tách frontend và backend với Spring Boot và Vue3
- Xây dựng hệ thống với các module doanh nghiệp sẵn có

## Từ khóa

- **Low-Code**: Phương pháp phát triển phần mềm giảm thiểu việc viết mã thủ công.
- **RAG**: Retrieval-Augmented Generation, kỹ thuật tăng cường sinh văn bản bằng truy xuất tri thức.

---

Nguồn dữ kiện: [jeecgboot/JeecgBoot](https://github.com/jeecgboot/JeecgBoot) · Giấy phép: Apache-2.0 · 48.832 sao · Quét ngày 2026-12-19

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
