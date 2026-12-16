# JeecgBoot: Nền tảng Low-Code AI miễn phí và mã nguồn mở

![JeecgBoot: Nền tảng Low-Code AI miễn phí và mã nguồn mở](card-vi.svg)

> Dùng một câu nói để AI tự động dựng toàn bộ hệ thống phần mềm.

**JeecgBoot là nền tảng AI low-code miễn phí, mã nguồn mở, tích hợp sẵn quyền hạn, luồng công việc, báo cáo và kho tri thức AI.**

## 🎯 Bạn sẽ làm ra được gì

Khởi động thành công ứng dụng JeecgBoot qua Docker, truy cập được giao diện web phía trước và API phía sau.

## Vấn đề nó giải quyết

Các lập trình viên và doanh nghiệp thường lãng phí thời gian khi phải xây dựng lại từ đầu các tính năng cơ bản như phân quyền, quản lý người dùng và đa thuê bao cho mỗi dự án mới. Việc này tốn kém chi phí, dễ sót lỗ hổng bảo mật và khó duy trì chất lượng mã nguồn.

> 💡 **Hình dung đời thường:** Giống như việc bạn mua một ngôi nhà đã hoàn thiện phần móng, hệ thống điện nước và cửa chính chắc chắn, sau đó chỉ việc nhờ thợ trang trí nội thất theo đúng ý muốn thay vì tự tay trộn vữa xây từng viên gạch.

## Ai nên xem

- Nhà phát triển Java tìm kiếm một nền tảng low-code mã nguồn mở
- Doanh nghiệp muốn tự động hóa việc xây dựng hệ thống quản lý nội bộ
- Người dùng muốn trải nghiệm công nghệ lập trình tự nhiên bằng AI

## ⚠️ Lưu ý trước khi dùng

- Yêu cầu quen thuộc với môi trường Java và Docker.
- Phù hợp với các hệ thống quản trị doanh nghiệp (OA, ERP, CRM) hơn là các ứng dụng web thuần túy cho người dùng cuối.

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

### Bước 1 · Tải mã nguồn

**Mục đích:** Lấy toàn bộ mã nguồn của dự án JeecgBoot từ kho lưu trữ GitHub về máy.

1. Mở terminal và chạy lệnh dòng lệnh git clone bên dưới.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
git clone https://github.com/jeecgboot/JeecgBoot.git
```

✅ **Bạn sẽ thấy:** Thư mục JeecgBoot được tạo xuống máy tính.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Vào thư mục dự án

**Mục đích:** Di chuyển vào thư mục vừa tải về để thực hiện các bước tiếp theo.

1. Chạy lệnh chuyển thư mục trong terminal.

```bash
cd JeecgBoot
```

✅ **Bạn sẽ thấy:** Terminal chuyển vào thư mục JeecgBoot.

<sub>Căn cứ: `README`</sub>

### Bước 3 · Khởi động bằng Docker

**Mục đích:** Chạy tập lệnh tự động để khởi chạy toàn bộ hệ thống bằng Docker Compose.

1. Chạy lệnh khởi động Docker trên terminal.

```bash
./start-docker-compose.sh
```

✅ **Bạn sẽ thấy:** Hệ thống khởi chạy thành công, giao diện sẵn sàng tại cổng 80 và API tại cổng 8080.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Truy cập giao diện web tại địa chỉ cục bộ và API với tài khoản mặc định admin / 123456.

## 🚀 Làm tiếp

- Khám phá tính năng AI Skills để tạo ứng dụng bằng ngôn ngữ tự nhiên
- Cấu hình AI Knowledge Base và trợ lý ảo

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Nền tảng chung**: Cung cấp sẵn hệ thống quản lý người dùng, phân quyền, đa thuê bao và các tính năng doanh nghiệp cốt lõi. _(Căn cứ: `README`)_
2. **AI sinh nghiệp vụ**: AI chỉ tập trung tạo phần nghiệp vụ khác biệt thông qua các Skills cấu hình sẵn. _(Căn cứ: `README`)_
3. **Mở rộng nguồn**: Hệ thống cho phép điều chỉnh mã nguồn Java và Vue tùy ý sau khi sinh ra. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **AI 应用平台** | Nền tảng ứng dụng AI tích hợp quản lý mô hình, trợ lý chat và quy trình | `README` |
| **Online在线开发** | Môi trường phát triển low-code trực tuyến cho biểu mẫu và báo cáo | `README` |
| **系统管理** | Quản lý hệ thống, phân quyền chi tiết và đa thuê bao | `README` |

## Học được gì từ thiết kế này

- Nền tảng low-code kết hợp AI giúp giảm thiểu việc viết các mã CRUD lặp đi lặp lại.
- Kiến trúc sẵn sàng cho doanh nghiệp với phân quyền chi tiết, đa thuê bao và quản lý quy trình.
- Tách biệt rõ ràng giữa các phần chung có sẵn và phần nghiệp vụ riêng do AI sinh ra.

## Từ khóa

- **Low-Code**: Phương pháp phát triển phần mềm cho phép tạo ứng dụng nhanh chóng thông qua cấu hình trực quan thay vì viết toàn bộ mã nguồn.
- **AI Skills**: Các kỹ năng đóng gói sẵn cho phép trợ lý AI thực hiện các tác vụ tạo mã, tạo bảng hoặc thiết kế giao diện tự động.
- **RAG**: Kỹ thuật tăng cường sinh xuất cho phép mô hình ngôn ngữ lớn tra cứu thông tin từ cơ sở tri thức riêng của doanh nghiệp.
- **Multi-tenancy**: Kiến trúc đa thuê bao cho phép nhiều khách hàng cùng sử dụng một hệ thống nhưng dữ liệu được cô lập hoàn toàn.

---

Nguồn dữ kiện: [jeecgboot/JeecgBoot](https://github.com/jeecgboot/JeecgBoot) · Giấy phép: Apache-2.0 · 48.799 sao · Quét ngày 2026-12-16

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
