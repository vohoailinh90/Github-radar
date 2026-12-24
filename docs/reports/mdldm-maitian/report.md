---
id: R-mdldm-maitian
title: Mạch Điền (麦田): một video, điền sẵn lên nhiều nền tảng
date: 2026-12-23
audience: người không chuyên IT/AI
language: vi
---
# Mạch Điền (麦田): một video, điền sẵn lên nhiều nền tảng

**Ngày lấy dữ liệu: 23/12/2026.** Số sao, fork, issue lấy từ GitHub ngày này [S2]; nội dung mô tả lấy từ repo ở commit `1912eb1` [S1]. Người viết **chưa cài và chưa chạy** công cụ.

## Kết luận ngắn

Mạch Điền (麦田, “ruộng lúa mạch”) là công cụ miễn phí (MIT [S2]) giúp một người làm nội dung **điền một video lên nhiều nền tảng** rồi gom số liệu về một bảng theo dõi [S1]. Nên thử nếu bạn đăng **Bilibili, Douyin, Xiaohongshu** hoặc kênh Trung Quốc khác cùng YouTube, X, Instagram. Nếu chỉ đăng YouTube thì không đáng công cài. Độ khó: **Khó** với người không quen dòng lệnh. Tài liệu chủ yếu bằng tiếng Trung.

## Hồ sơ nhanh

| Mục | Giá trị |
|---|---|
| Sao | 3.311 |
| Fork | 758 |
| Issue mở | 6 |
| Giấy phép | MIT |
| Cập nhật | 22/12/2026 |
| Bản mới nhất | v0.5.0 |

Số liệu: [S2]; phiên bản và trạng thái: [S1].

## Thuật ngữ cần biết trước

Terminal: cửa sổ gõ lệnh. Git clone: tải toàn bộ mã về máy. Node.js: môi trường chạy chương trình JavaScript. Skill: tập hướng dẫn cho trợ lý AI. Tiện ích: phần mở rộng của trình duyệt. Feishu: ứng dụng nhắn tin công việc. Tunnel: đường nối để truy cập máy từ ngoài.

## Nó làm được gì

- Bạn bảo trợ lý AI “整理发布” (sắp xếp đăng bài): nó xem video, viết chữ cho từng nền tảng và tạo tệp kế hoạch [S1].
- Một tiện ích Chrome (麦田发布助手) điền tiêu đề, ảnh bìa, lịch đăng vào trang tải lên, dùng trình duyệt bạn đã đăng nhập sẵn [S1].
- YouTube, X, Instagram: tự gửi sau khi đối chiếu. Bốn nền tảng Trung Quốc (Bilibili, Douyin, Xiaohongshu, Video Account của WeChat) chỉ điền, **bạn tự bấm đăng** [S1].
- Mỗi ngày thu lượt xem, tương tác, người theo dõi; có bảng theo dõi trên web và thông báo qua Feishu [S1].

Ví dụ minh họa: mỗi tuần một video, trước đây mở sáu trang để dán chữ, nay chỉ kiểm tra rồi bấm đăng.

## Cách bắt đầu

**Cần chuẩn bị:** Máy Mac hoặc Windows 10/11 bật thường xuyên, Node.js 22.5 trở lên, Google Chrome, Git [S1] [S3]; muốn AI viết chữ thì thêm một trợ lý như Claude Code hoặc Codex, có thể tốn phí riêng [S1].

1. Cài Node.js (nodejs.org), Git và Chrome [S3].
2. Trong Terminal chạy `git clone https://github.com/CzzzzzzJ/mdldm-maitian.git`, rồi `cd mdldm-maitian` [S1].
3. Xem thử bằng dữ liệu giả: `node src/demo.mjs`, mở `http://localhost:8788/?key=demo` [S1].
4. Khi quyết định dùng thật: `node src/init.mjs` (trình cài đặt), thêm tiện ích và đăng nhập trong Chrome riêng, rồi `node src/hub.mjs doctor` để kiểm tra [S1].

README còn có lệnh cài một dòng tải và chạy kịch bản từ mạng; hãy đọc kịch bản trước khi chạy [S1].

## Hạn chế và rủi ro

- **Rủi ro tài khoản:** tự động điền trên nền tảng có thể bị hạn chế. README cố giảm rủi ro (không lưu mật khẩu; riêng bốn nền tảng Trung Quốc bạn bấm đăng), nhưng không bảo đảm [S1].
- **Phiên đăng nhập nằm trên máy** (thư mục `chrome-profile/`); ai vào được máy có thể dùng tài khoản [S1].
- Tiện ích Chrome tự cập nhật từ cửa hàng và công cụ dùng chính mã của tiện ích đó; bạn phải tin người phát hành [S1].
- Mở ra mạng ngoài (tunnel) cần đặt mật khẩu hoặc xác thực [S1].
- Trang cuối trình cài có liên kết quảng bá của tác giả; tắt bằng `"learnLinks": false` [S1].

## Phù hợp và không phù hợp

- **Phù hợp:** Người làm video đăng nhiều nền tảng, nhất là thị trường Trung Quốc, có người hỗ trợ kỹ thuật.
- **Chưa nên dùng:** Chỉ đăng một hai kênh; không muốn dùng dòng lệnh; không đọc được tiếng Trung.

## Điều chưa xác minh

- Mọi mô tả hành vi dựa trên tài liệu và mã của repo, chưa chạy thử.
- Số sao, fork, issue đổi từng ngày.

## Nguồn

Số liệu lấy ngày 23/12/2026.

- [S1] CzzzzzzJ/mdldm-maitian, README.md: <https://github.com/CzzzzzzJ/mdldm-maitian/blob/1912eb1518d1a86545f3b52920214f33217c8709/README.md>
- [S2] CzzzzzzJ/mdldm-maitian, GitHub, siêu dữ liệu repo: sao 3.311, fork 758, issue mở 6, giấy phép MIT, pushed_at 2026-12-22: <https://github.com/CzzzzzzJ/mdldm-maitian>
- [S3] CzzzzzzJ/mdldm-maitian, agent-install.md: <https://github.com/CzzzzzzJ/mdldm-maitian/blob/1912eb1518d1a86545f3b52920214f33217c8709/agent-install.md>
