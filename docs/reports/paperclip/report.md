---
id: R-paperclip
title: Paperclip: quản lý một đội trợ lý AI như quản lý công ty
date: 2026-12-23
audience: người không chuyên IT/AI
language: vi
---
# Paperclip: quản lý một đội trợ lý AI như quản lý công ty

**Ngày lấy dữ liệu: 23/12/2026.** Số sao, fork, issue lấy từ GitHub ngày này [S2]; nội dung mô tả lấy từ repo ở commit `c0ad562` [S1]. Người viết **chưa cài và chưa chạy** công cụ.

## Kết luận ngắn

Paperclip là phần mềm tự cài (MIT [S2]) để **điều phối nhiều trợ lý AI** (agent: chương trình AI tự làm việc) qua một bảng công việc có sơ đồ tổ chức, ngân sách và khâu duyệt [S1]. Nó không tự làm việc thay: bạn mang đến trợ lý như Claude Code hay Codex, Paperclip giao và theo dõi việc [S1]. Nên thử nếu bạn **đã chạy vài trợ lý cùng lúc** và bị rối. Độ khó: **Trung bình**.

## Hồ sơ nhanh

| Mục | Giá trị |
|---|---|
| Sao | 123.895 |
| Fork | 20.687 |
| Issue mở | 7.017 |
| Giấy phép | MIT |
| Cập nhật | 23/12/2026 |
| Bản mới nhất | v2026.1221.0 |

Số liệu: [S2]; phiên bản và trạng thái: [S1].

## Thuật ngữ cần biết trước

Agent (trợ lý AI): chương trình AI tự làm việc. Heartbeat: tín hiệu đánh thức trợ lý theo đợt. Khóa API: mã để dùng dịch vụ AI và bị tính phí. npx: lệnh đi kèm Node.js, tải và chạy chương trình. localhost: địa chỉ chỉ máy bạn mở được. Telemetry: gửi số liệu sử dụng về nhà phát triển.

## Nó làm được gì

- Bạn đặt mục tiêu, “tuyển” trợ lý vào các vai (CEO, kỹ sư, marketing), duyệt chiến lược rồi theo dõi trên bảng điều khiển [S1].
- Trợ lý thức dậy theo “nhịp tim” (heartbeat): được giao việc, có tin nhắn mới, hoặc đến giờ hẹn [S1].
- Ngân sách theo công ty, trợ lý, dự án; cảnh báo ngưỡng và tạm dừng khi chạm giới hạn. Việc đang chạy có thể làm trễ lệnh dừng [S1].
- Khâu duyệt: phê duyệt, tạm dừng, đổi người hoặc dừng việc khi cần; mọi thay đổi có nhật ký [S1].

Ví dụ minh họa: một trợ lý soạn báo cáo tuần theo lịch, trợ lý khác kiểm tra, bạn chỉ duyệt bản cuối.

## Cách bắt đầu

**Cần chuẩn bị:** Node.js 24.11 trở lên, và ít nhất một trợ lý AI (kèm tài khoản hoặc khóa API của nó) [S1].

1. Cài Node.js 24.11 trở lên (nodejs.org) [S1].
2. Mở Terminal, chạy `npx paperclipai@latest onboard --yes` [S1].
3. Mở trang web trên máy (mặc định `http://localhost:3100`), tạo trợ lý đầu tiên theo hướng dẫn 5 phút [S1].
4. Đặt ngân sách nhỏ trước khi giao việc đầu tiên, và xem nhật ký chạy [S1].

Mặc định chỉ truy cập từ chính máy đó (loopback). Muốn dùng trong mạng nội bộ: thêm `--bind lan` hoặc `--bind tailnet` để bật chế độ có đăng nhập [S1].

## Hạn chế và rủi ro

- **Chi phí:** phần mềm miễn phí nhưng trợ lý AI tính tiền theo lượng dùng; chạy tự động 24/7 có thể tốn nhiều [S1].
- **Thu thập số liệu sử dụng ẩn danh bật mặc định**; tắt bằng `telemetry.enabled: false` trong tệp cấu hình [S1].
- **Quyền của trợ lý:** kết nối GitHub, Notion…, nên đặt thao tác là hỏi trước (Ask first) [S1].
- Dự án thay đổi rất nhanh: 7.017 issue mở; một số tính năng ghi là thử nghiệm [S1] [S2].

## Phù hợp và không phù hợp

- **Phù hợp:** Người làm một mình hoặc nhóm nhỏ đã dùng nhiều trợ lý AI cho việc lặp lại.
- **Chưa nên dùng:** Chưa dùng trợ lý AI nào; chỉ cần một trợ lý trò chuyện; không chấp nhận rủi ro chi phí tự động.

## Điều chưa xác minh

- Mọi mô tả hành vi dựa trên tài liệu và mã của repo, chưa chạy thử.
- Số sao, fork, issue đổi từng ngày.

## Nguồn

Số liệu lấy ngày 23/12/2026.

- [S1] paperclipai/paperclip, README.md: <https://github.com/paperclipai/paperclip/blob/c0ad5627a5023828fcd05818270334923fa27b06/README.md>
- [S2] paperclipai/paperclip, GitHub, siêu dữ liệu repo: sao 123.895, fork 20.687, issue mở 7.017, giấy phép MIT, pushed_at 2026-12-23: <https://github.com/paperclipai/paperclip>
- [S3] paperclipai/paperclip, LICENSE: <https://github.com/paperclipai/paperclip/blob/c0ad5627a5023828fcd05818270334923fa27b06/LICENSE>
