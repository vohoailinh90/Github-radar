---
id: R-founder-skill
title: Founder skill: kiểm tra ý tưởng kinh doanh bằng 11 “trợ lý” Claude
date: 2026-12-23
audience: người không chuyên IT/AI
language: vi
---
# Founder skill: kiểm tra ý tưởng kinh doanh bằng 11 “trợ lý” Claude

**Ngày lấy dữ liệu: 23/12/2026.** Số sao, fork, issue lấy từ GitHub ngày này [S2]; nội dung mô tả lấy từ repo ở commit `fd9385b` [S1]. Người viết **chưa cài và chưa chạy** công cụ.

## Kết luận ngắn

Founder skill là bộ **11 skill** miễn phí (giấy phép MIT [S3]) cho Claude. **Skill** là một tập hướng dẫn viết sẵn để trợ lý AI làm một loại việc theo đúng quy trình. Bộ này đóng vai hội đồng quản trị, giám đốc tài chính, giám đốc marketing và 100 “người mua giả lập” để soi ý tưởng trước khi bạn chi tiền [S1]. Nên thử nếu bạn **đang có một ý tưởng cụ thể** và đã dùng Claude. Độ khó: **Dễ**.

## Hồ sơ nhanh

| Mục | Giá trị |
|---|---|
| Sao | 7.019 |
| Fork | 935 |
| Issue mở | 25 |
| Giấy phép | MIT |
| Cập nhật | 07/10/2026 |
| Thẻ phiên bản | 0 |

Số liệu: [S2]; phiên bản và trạng thái: [S1].

## Thuật ngữ cần biết trước

Skill: tập hướng dẫn viết sẵn cho trợ lý AI. Trợ lý phụ (sub-agent): một phiên AI con do phiên chính tạo ra. Terminal: cửa sổ gõ lệnh. Khóa API: mã bí mật để chương trình dùng dịch vụ. Điểm hòa vốn: mức bán đủ bù mọi chi phí. MIT: cho dùng, sửa, chia sẻ miễn phí.

## Nó làm được gì

- Bạn kể ý tưởng, ví dụ quán matcha bán 6,50 USD một ly. Bộ skill lần lượt: chấm ý tưởng, tìm đối thủ, hỏi người mua giả lập, chọn giá, dựng lời chào hàng, tính lãi lỗ, lập kế hoạch marketing, thương hiệu, vận hành, ra mắt, rồi gộp thành kế hoạch kinh doanh [S1].
- Kết quả được lưu trong thư mục `founder/` của dự án; bước sau đọc kết quả bước trước [S1].
- Phần tính toán do 4 công cụ Python chạy, không gọi mạng: lãi mỗi sản phẩm, điểm hòa vốn (mức bán đủ bù chi phí), khoảng giá chấp nhận được và kế hoạch [S1].

Ví dụ trong repo, với số liệu đầu vào của tác giả (không phải số thật của bạn): mỗi ly lãi 4,76 USD sau chi phí riêng, hòa vốn ở 186 ly/ngày, cần 34.092 USD tiền mặt trước khi tự nuôi được mình [S1].

## Cách bắt đầu

**Cần chuẩn bị:** Claude Code (trợ lý AI chạy trong cửa sổ dòng lệnh) và Python 3.8 trở lên cho các công cụ tính; không cần khóa API, không phải `pip install` gì [S1]. Bộ skill miễn phí, còn bản thân Claude có thể tính phí theo gói bạn dùng.

1. Mở Claude Code, gõ `/plugin marketplace add Jakeschincariol/founder-skill` rồi Enter (lệnh trong Claude, không phải trong terminal) [S1].
2. Gõ tiếp `/plugin install founder-skill@founder-skill` [S1].
3. Gõ `/founder-skill:founder-consumer --quick` và kể ý tưởng của bạn để thử nhanh [S1].

Không có Claude Code: dán nội dung một tệp `SKILL.md` vào đầu cuộc trò chuyện; khi đó mất phần trợ lý phụ và công cụ Python [S1].

## Hạn chế và rủi ro

- **Người mua là giả lập, không phải khách thật.** Chính tác giả nói mô hình AI hay dễ dãi, nên coi tỉ lệ mua là mức trần và phải thử với người thật [S1].
- **Số liệu chỉ đúng bằng đầu vào.** Hỏi giá thật từ nhà cung cấp; thuế và lương hỏi kế toán [S1].
- **Tốn hạn mức:** bảng người mua mặc định gọi 100 trợ lý phụ; dùng `--quick` khi thử [S4].
- Không phải tư vấn tài chính, pháp lý hay thuế. “Hội đồng” áp dụng khung lý thuyết đã xuất bản, không phải ý kiến của Hormozi, Thiel hay Jobs [S1].

## Phù hợp và không phù hợp

- **Phù hợp:** Người sắp mở quán, bán sản phẩm hoặc làm dịch vụ nhỏ; muốn có danh sách câu hỏi và phản đối để đem đi hỏi khách thật.
- **Chưa nên dùng:** Muốn dự báo doanh thu đáng tin; chưa dùng Claude; cần số liệu thị trường đã được kiểm chứng.

## Điều chưa xác minh

- Mọi mô tả hành vi dựa trên tài liệu và mã của repo, chưa chạy thử.
- Số sao, fork, issue đổi từng ngày.

## Nguồn

Số liệu lấy ngày 23/12/2026.

- [S1] Jakeschincariol/founder-skill, README.md: <https://github.com/Jakeschincariol/founder-skill/blob/fd9385b0cfe1b96bebce3898fbd506d73eff5a9d/README.md>
- [S2] Jakeschincariol/founder-skill, GitHub, siêu dữ liệu repo: sao 7.019, fork 935, issue mở 25, giấy phép MIT, pushed_at 2026-10-07: <https://github.com/Jakeschincariol/founder-skill>
- [S3] Jakeschincariol/founder-skill, LICENSE: <https://github.com/Jakeschincariol/founder-skill/blob/fd9385b0cfe1b96bebce3898fbd506d73eff5a9d/LICENSE>
- [S4] Jakeschincariol/founder-skill, skills/founder-consumer/SKILL.md: <https://github.com/Jakeschincariol/founder-skill/blob/fd9385b0cfe1b96bebce3898fbd506d73eff5a9d/skills/founder-consumer/SKILL.md>
