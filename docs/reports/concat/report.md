---
id: R-concat
title: Concat: phần mềm dựng video miễn phí chạy ngay trên máy bạn
date: 2026-12-23
audience: người không chuyên IT/AI
language: vi
---
# Concat: phần mềm dựng video miễn phí chạy ngay trên máy bạn

**Ngày lấy dữ liệu: 23/12/2026.** Số sao, fork, issue lấy từ GitHub ngày này [S2]; nội dung mô tả lấy từ repo ở commit `3188d86` [S1]. Người viết **chưa cài và chưa chạy** công cụ.

## Kết luận ngắn

Concat là phần mềm **dựng video mã nguồn mở** cho Windows, macOS, Linux và Android, định vị là lựa chọn thay CapCut [S1] [S2]. Theo README: không watermark (dấu chìm đè lên video), không tài khoản, không trả phí, video không rời máy [S1]. Nên thử nếu bạn làm video ngắn và ngại đưa video lên dịch vụ của người khác. Độ khó: **Dễ**. Phần mềm còn ở bản **beta** (đang hoàn thiện, còn lỗi) [S1].

## Hồ sơ nhanh

| Mục | Giá trị |
|---|---|
| Sao | 29.348 |
| Fork | 3.571 |
| Issue mở | 423 |
| Giấy phép | AGPL-3.0 |
| Bản mới nhất | v0.2.14 |
| Trạng thái | Beta |

Số liệu: [S2]; phiên bản và trạng thái: [S1].

## Thuật ngữ cần biết trước

Mã nguồn mở: ai cũng xem được mã. Watermark: dấu chìm đè lên video. Beta: bản thử, còn lỗi. MCP: chuẩn nối trợ lý AI với công cụ. Ký số: chứng nhận tệp đến từ đúng người phát hành. AGPL: giấy phép buộc công khai mã nếu bạn sửa và cung cấp cho người khác.

## Nó làm được gì

- Cắt ghép nhiều lớp, tiêu đề, hiệu ứng, chuyển cảnh, chỉnh tốc độ, xuất tới 4K [S1].
- AI chạy trên máy: tự tạo phụ đề, tách giọng nói khỏi nhạc hoặc tiếng ồn, xóa nền, đọc văn bản thành tiếng [S1].
- Mô hình AI tải một lần trong phần Settings, sau đó dùng được khi không có mạng [S1].
- Cho người dùng nâng cao: có máy chủ MCP (cổng để trợ lý AI điều khiển phần mềm) [S1].

Ví dụ minh họa: quay video dạy nấu ăn, để Concat tạo phụ đề theo ngôn ngữ bạn nói (hãy thử xem tiếng Việt đạt không), tách tiếng ồn bếp, rồi xuất video dọc cho TikTok.

## Cách bắt đầu

**Cần chuẩn bị:** Một máy Windows (x86_64), macOS, Linux hoặc điện thoại Android. Dung lượng mô hình AI tùy chọn xem trên trang chủ [S1].

1. Vào trang chính thức concatapp.com hoặc mục Releases trên GitHub; README cảnh báo bản ở nơi khác, đòi tiền hay có quảng cáo, không phải của dự án [S1].
2. Tải và cài bản đúng máy. Windows báo SmartScreen (bản chưa ký số): More info › Run anyway, chỉ làm với bản tải từ nguồn chính thức [S1].
3. Kéo video vào, cắt một đoạn, thử phụ đề tự động (lần đầu sẽ tải mô hình), rồi Export [S1].

macOS không mở được bản chưa ký: chạy `xattr -dr com.apple.quarantine /Applications/Concat.app` trong Terminal [S1].

## Hạn chế và rủi ro

- **Bản beta:** giữ bản gốc của video, đừng dựa vào nó cho việc gấp khi chưa thử [S1].
- **Windows và macOS chưa ký số**, hệ điều hành sẽ cảnh báo; bản Windows trên chip ARM đang tạm ngưng [S1].
- **Giấy phép:** AGPL-3.0; muốn đưa mã vào sản phẩm đóng thì có điều kiện theo doanh thu (dưới 100.000 USD/năm miễn phí, trên đó mua giấy phép). Dựng video của riêng bạn không liên quan [S1] [S3].
- Nhân bản giọng nói: chỉ dùng giọng của mình hoặc người đã đồng ý.
- README có mục nhà tài trợ trả phí; đó là quảng cáo [S1].

## Phù hợp và không phù hợp

- **Phù hợp:** Người làm video TikTok, Reels, YouTube, bài giảng quay màn hình; muốn riêng tư và không watermark.
- **Chưa nên dùng:** Cần phần mềm đã ổn định cho sản xuất chuyên nghiệp; cần kho mẫu và nhạc có sẵn kiểu dịch vụ trực tuyến.

## Điều chưa xác minh

- Mọi mô tả hành vi dựa trên tài liệu và mã của repo, chưa chạy thử.
- Số sao, fork, issue đổi từng ngày.

## Nguồn

Số liệu lấy ngày 23/12/2026.

- [S1] jub0t/Concat, README.md: <https://github.com/jub0t/Concat/blob/3188d86cea61b551e4a6043eef225fefa99876a9/README.md>
- [S2] jub0t/Concat, GitHub, siêu dữ liệu repo: sao 29.348, fork 3.571, issue mở 423, pushed_at 2026-12-23: <https://github.com/jub0t/Concat>
- [S3] jub0t/Concat, LICENSING.md: <https://github.com/jub0t/Concat/blob/3188d86cea61b551e4a6043eef225fefa99876a9/LICENSING.md>
- [S4] jub0t/Concat, git ls-remote --tags: 45 thẻ, mới nhất v0.2.14: <https://github.com/jub0t/Concat/tags>
