---
id: R-jeecgboot
title: JeecgBoot: nền tảng ít code để dựng phần mềm quản lý doanh nghiệp
date: 2026-12-23
audience: người không chuyên IT/AI
language: vi
---
# JeecgBoot: nền tảng ít code để dựng phần mềm quản lý doanh nghiệp

**Ngày lấy dữ liệu: 23/12/2026.** Số sao, fork, issue lấy từ GitHub ngày này [S2]; nội dung mô tả lấy từ repo ở commit `909c804` [S1]. Người viết **chưa cài và chưa chạy** công cụ.

## Kết luận ngắn

JeecgBoot là nền tảng **low-code** (tạo phần mềm chủ yếu bằng cấu hình, ít viết mã) miễn phí, giấy phép Apache-2.0, để dựng hệ thống quản lý như kho, khách hàng, duyệt đơn [S1] [S2]. Những phần khó làm lại (người dùng, phân quyền, quy trình duyệt, báo cáo) có sẵn [S1]. Đây là công cụ **cho đội lập trình Java**; người không chuyên chỉ nên xem demo. Độ khó: **Khó**.

## Hồ sơ nhanh

| Mục | Giá trị |
|---|---|
| Sao | 48.859 |
| Fork | 16.210 |
| Issue mở | 20 |
| Giấy phép | Apache-2.0 |
| Phiên bản | 3.9.6 |
| Cập nhật | 02/12/2026 |

Số liệu: [S2]; phiên bản và trạng thái: [S1].

## Thuật ngữ cần biết trước

Low-code: dựng phần mềm bằng cấu hình, ít viết mã. BPM: quy trình duyệt theo bước. Multi-tenancy: nhiều công ty khách dùng chung hệ thống nhưng dữ liệu tách. Docker: chạy phần mềm trong hộp cô lập. Tệp hosts: bảng tên địa chỉ của máy. Apache-2.0: cho dùng cả thương mại miễn phí.

## Nó làm được gì

- **Phân quyền** tới từng nút và từng phần dữ liệu, nhiều tổ chức khách dùng chung một hệ thống (SaaS multi-tenancy) [S1].
- **Quy trình duyệt** (BPM): ví dụ nghỉ quá 3 ngày phải qua trưởng phòng và giám đốc [S1].
- Biểu mẫu, báo cáo, màn hình số liệu, trợ lý trò chuyện và kho kiến thức AI [S1].
- Với Claude Code và bộ JeecgBoot Skills, mô tả một câu để sinh mã và cấu hình; người vẫn cần kiểm tra và ghép phần nghiệp vụ [S1].

Ví dụ từ README: “Dựng mô-đun quản lý thiết bị có tên, mẫu, trạng thái, ngày mua” để sinh mã giao diện, máy chủ, bảng dữ liệu và quyền menu [S1].

## Cách bắt đầu

**Cần chuẩn bị:** Docker, docker-compose, Maven, pnpm, Git và quyền quản trị máy (kịch bản sửa tệp hosts) [S1] [S3]. Docker chạy phần mềm trong “hộp” riêng; Maven và pnpm là công cụ biên dịch.

1. Cài Git, Docker Desktop, Maven và pnpm trước [S1] [S3].
2. Trong Terminal: `git clone https://github.com/jeecgboot/JeecgBoot.git`, rồi `cd JeecgBoot` [S1].
3. Đọc `start-docker-compose.sh` rồi chạy `./start-docker-compose.sh` (Windows: `start-docker-compose.bat`). Lần đầu biên dịch lâu [S1] [S3].
4. Mở `http://localhost`, đăng nhập `admin / 123456` và đổi mật khẩu ngay [S1].

Muốn chỉ xem: README có bản demo trực tuyến (boot3.jeecg.com) [S1].

## Hạn chế và rủi ro

- **Mật khẩu mặc định** `admin/123456` và mật khẩu cơ sở dữ liệu `root` trong cấu hình Docker: chỉ dùng thử trên máy riêng, đổi hết trước khi đưa lên mạng [S1] [S4].
- Cổng cơ sở dữ liệu (13306) được mở ra máy chủ; chặn bằng tường lửa khi triển khai [S4].
- Kịch bản khởi động ghi thêm vào tệp hosts bằng quyền quản trị (sudo) [S3].
- Tài liệu trợ giúp và cộng đồng chủ yếu bằng tiếng Trung; README quảng bá dịch vụ riêng của nhà phát hành [S1].

## Phù hợp và không phù hợp

- **Phù hợp:** Đội lập trình Java + Vue cần dựng hệ thống nội bộ nhiều bảng, nhiều quyền, nhiều khâu duyệt.
- **Chưa nên dùng:** Trang giới thiệu, ứng dụng cho người tiêu dùng, đội không dùng Java, hoặc nhu cầu rất nhỏ [S1].

## Điều chưa xác minh

- Mọi mô tả hành vi dựa trên tài liệu và mã của repo, chưa chạy thử.
- Số sao, fork, issue đổi từng ngày.

## Nguồn

Số liệu lấy ngày 23/12/2026.

- [S1] jeecgboot/JeecgBoot, README.en-US.md: <https://github.com/jeecgboot/JeecgBoot/blob/909c80430912d03b9ebd090b64919a3e187cf183/README.en-US.md>
- [S2] jeecgboot/JeecgBoot, GitHub, siêu dữ liệu repo: sao 48.859, fork 16.210, issue mở 20, giấy phép Apache-2.0, pushed_at 2026-12-02: <https://github.com/jeecgboot/JeecgBoot>
- [S3] jeecgboot/JeecgBoot, start-docker-compose.sh: <https://github.com/jeecgboot/JeecgBoot/blob/909c80430912d03b9ebd090b64919a3e187cf183/start-docker-compose.sh>
- [S4] jeecgboot/JeecgBoot, docker-compose.yml: <https://github.com/jeecgboot/JeecgBoot/blob/909c80430912d03b9ebd090b64919a3e187cf183/docker-compose.yml>
