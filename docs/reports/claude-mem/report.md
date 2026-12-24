---
id: R18
title: Claude-Mem: trí nhớ giữa các phiên và cái giá
topic: ky-thuat
date: 2026-12-24
---
# Claude-Mem: trí nhớ giữa các phiên và cái giá

## Dành cho người mới

Phần này viết cho người đã dùng trợ lý viết mã và thấy phiền vì phiên nào nó cũng quên. Lệnh lấy từ README ở commit đã ghim [S1]; nhận định về rủi ro và chi phí có ghi **suy luận** là của người viết. Người viết chưa cài và chưa chạy.

- **Là gì:** một công cụ ghi lại những việc trợ lý đã làm, tóm thành ghi chú ngắn, và đưa lại cho phiên sau [S1].
- **Cách làm:** một trợ lý thứ hai đứng bên cạnh “ghi biên bản” trong khi trợ lý chính làm việc [S1].
- **Ai nên đọc tiếp:** người làm nhiều ngày trên cùng một dự án, hay phải kể lại bối cảnh.
- **Chi phí:** mã theo giấy phép Apache 2.0 [S2]. Nhưng trợ lý ghi chú vẫn tiêu hạn mức mô hình của bạn [S4].

**Thử lần đầu**

1. Nên thử trên một dự án không có dữ liệu nhạy cảm.
2. Chạy `npx claude-mem install` và chọn trợ lý cần gắn [S1].
3. Nếu không muốn gửi số liệu sử dụng: `npx claude-mem telemetry disable` [S1].
4. Làm một phiên ngắn, mở phiên mới, hỏi trợ lý phiên trước đã quyết định gì.

**Dấu hiệu đã chạy được:** phiên thứ hai trong cùng dự án mở ra đã có mục lục ghi chú của phiên trước [S1].

## Tóm tắt

Trợ lý viết mã bắt đầu mỗi phiên từ con số không: đọc lại tệp, hỏi lại câu cũ, mắc lại lỗi đã sửa. Claude-Mem giữ một cuốn sổ ở máy bạn và đầu mỗi phiên đưa một mục lục ngắn; chi tiết chỉ được mở khi cần [S1].

Đổi lại, bạn đặt vào máy một thành phần đọc **mọi thao tác** của trợ lý, chạy nền, tự cập nhật, và bật sẵn thống kê ẩn danh. Bài này dành nhiều chỗ cho phần đó. Người viết đọc kho ở commit `1bbfe6f` ngày 24/12/2026.

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Bộ nhớ dài hạn cho trợ lý viết mã [S1] |
| Phiên bản | 17.20.2 [S8] |
| Giấy phép | Apache 2.0, © 2026 Alex Newman [S2] [S3] |
| Công nghệ | Node.js, Bun, SQLite [S1] |
| Quy mô | 5.087 tệp được git theo dõi (người viết đếm) |
| Độ phổ biến | 124.011 sao và 10.944 fork, đọc ngày 24/12/2026 [S9] |

Số sao chỉ nói về độ phổ biến.

## Cách nó làm việc

README mô tả ba bước [S1].

1. **Trợ lý làm việc.** Các hook chuyển mỗi lần gọi công cụ (đọc gì, sửa gì, chạy gì) cho một tiến trình nhỏ trên máy, gọi là worker.
2. **Người ghi chú ghi lại.** Một trợ lý thứ hai biến hoạt động đó thành các ghi chú ngắn, và viết tóm tắt khi phiên kết thúc.
3. **Phiên sau đọc mục lục.** Trợ lý chính nhận danh sách gọn của các ghi chú liên quan, và chỉ lấy chi tiết khi cần.

Ghi nhớ bắt đầu được đưa vào từ phiên thứ hai của một dự án [S1].

Với Claude Code, hook được gắn vào nhiều sự kiện: khởi động phiên, mỗi câu bạn gửi, trước và sau khi dùng công cụ, khi dừng và khi kết thúc phiên [S5].

Ví dụ minh hoạ (**suy luận**, không phải kết quả chạy): thứ hai bạn và trợ lý tìm ra lỗi đăng nhập do lệch múi giờ. Thứ năm, trong phiên mới, mục lục đã có dòng về lỗi ấy. Trợ lý mở đúng ghi chú đó thay vì điều tra lại từ đầu.

## Tìm lại theo ba lớp

Công cụ tìm kiếm có ba bước để tiết kiệm token [S1].

- **search:** danh sách gọn kèm mã số, khoảng 50–100 token mỗi kết quả.
- **timeline:** việc gì xảy ra trước và sau.
- **get_observations:** chi tiết đầy đủ, chỉ cho mã đã chọn, khoảng 500–1.000 token mỗi mục.

README nói rõ: tỷ lệ đó **không** phải là số đo mức tiết kiệm đầu cuối, cũng không đo độ nhớ đúng [S1]. Người viết đánh giá cao việc ghi rõ như vậy.

## Chặn đọc cả tệp

Có một tính năng dễ gây ngạc nhiên: **cổng đọc tệp**, bật mặc định [S6]. Khi trợ lý định đọc nguyên một tệp mã đã có ghi chú, công cụ có thể chặn lại và đưa dòng thời gian ghi chú thay cho nội dung, kèm hướng dẫn đọc theo từng phần.

Tài liệu nêu các điều kiện: phiên Claude Code chính, tệp mã đọc được cấu trúc, nằm trong dự án, ít nhất 32 KB, không đổi từ lần ghi chú mới nhất, và lệnh đọc lấy cả tệp. Đọc một đoạn thì luôn được phép [S6].

Để làm việc này, worker có thể tự tải chương trình tree-sitter từ GitHub và chỉ chạy bản khớp mã băm đã ghim [S6]. Nếu bạn muốn trợ lý luôn đọc mã thật, hãy tắt cổng.

## Người ghi chú tiêu gì

Mặc định người ghi chú là Claude, dùng mô hình `haiku`, đăng nhập theo gói thuê bao; có thể đổi sang Codex, Gemini, OpenRouter hay máy chủ tương thích OpenAI [S4]. Nghĩa là trí nhớ **không miễn phí**: mỗi phiên có thêm lượt gọi mô hình.

Tài liệu cũng ghi rằng một số tính năng khác, ví dụ hỏi đáp trên kho ghi chú, tiêu hạn mức Claude kể cả khi bạn chọn nhà cung cấp khác [S4]. Người viết không tìm được con số chung cho mức tiêu thêm so với mức tiết kiệm; bạn nên tự đo trên dự án của mình.

## Dữ liệu ở đâu, đi đâu

README nói ghi nhớ nằm trong `~/.claude-mem` trên máy; đồng bộ đám mây là tuỳ chọn [S1]. Cần đọc kỹ mấy điểm.

- **Nội dung phiên** đi tới nhà cung cấp mô hình làm người ghi chú [S4].
- **Đồng bộ đám mây** qua cmem.ai: dùng thử 30 ngày, sau đó 12 đô mỗi tháng nếu tiếp tục. Trình cài có hỏi đăng ký; đặt `CLAUDE_MEM_ONLINE_OPTIN=false` để bỏ qua [S1].
- **Đoạn `<private>`** trong câu lệnh, đầu vào và kết quả công cụ bị loại trước khi lưu. Nhưng khi bạn hoặc trợ lý lưu tay ở worker máy, chữ được giữ nguyên như đã gửi [S1].
- **Ảnh chụp màn hình** từ công cụ được giữ lại theo mặc định; chỉ tải lên khi bật đồng bộ [S1].

Sổ ghi chú là bản tóm tắt công việc của bạn nằm sẵn trên đĩa. Người viết **suy luận** rằng nên coi nó nhạy cảm như mã nguồn: ai đọc được thư mục đó sẽ biết bạn đã làm gì. Thẻ `<private>` chỉ che phần bạn nhớ đánh dấu, không tự nhận ra mật khẩu.

## Thống kê và tự cập nhật

Hai mặc định này cần người dùng biết.

**Thống kê ẩn danh bật sẵn** (qua PostHog), định danh bằng một mã ngẫu nhiên của lần cài. Tắt bằng `npx claude-mem telemetry disable`; biến `DO_NOT_TRACK` cũng được tôn trọng [S7]. Tài liệu liệt kê các trường được gửi theo danh sách trắng [S7].

**Tự cập nhật bật sẵn.** Mỗi ngày một lần, công cụ kiểm bản mà chủ dự án đã chọn đẩy ra, đợi lúc bạn không làm việc rồi cài; nếu bận liên tục thì sau một ngày vẫn cài [S1]. Tài liệu tự cập nhật nói bản cài phải được npm xác nhận là do quy trình phát hành của dự án công bố [S10]. Tắt bằng `CLAUDE_MEM_AUTO_UPDATE` bằng `false` trong `~/.claude-mem/settings.json` [S1].

Với một công cụ đọc mọi thao tác của trợ lý, tự cập nhật nghĩa là bạn tin cả những bản tương lai. Trong môi trường công ty, người viết khuyên (**suy luận**) tắt tự cập nhật và ghim phiên bản.

## Cài đặt và gỡ

Hai đường cài: `npx claude-mem install`, hoặc thêm marketplace và cài plugin trong Claude Code [S1]. README cảnh báo `npm install -g claude-mem` chỉ cài thư viện, không gắn hook [S1].

Yêu cầu Node.js 20.19 trở lên trong nhánh 20, hoặc 22.12 trở lên; Bun được tự cài nếu thiếu [S1]. Riêng OpenClaw, README đưa lệnh tải script từ mạng rồi chạy thẳng bằng `bash` [S1]; hãy tải về đọc trước khi chạy.

## Đọc lại sổ ghi chú

Sau khi chạy `npx claude-mem start` rồi `npx claude-mem status`, bạn mở được trang xem trên máy, ở đó có danh sách yêu cầu, ghi nhớ và cài đặt [S1]. Đây là chỗ nên ghé mỗi tuần một lần. Người viết đề xuất, như một thói quen (**suy luận**), ba việc khi ghé:

- Đọc vài ghi chú mới nhất xem có đúng với việc đã làm không.
- Tìm xem có mật khẩu, khoá hay dữ liệu khách hàng nào lọt vào không.
- Xoá hoặc sửa những kết luận đã hết đúng, để phiên sau không học lại điều sai.

Một trí nhớ không ai kiểm giống một cuốn sổ tay không ai đọc lại: lỗi trong đó sống lâu hơn lỗi trong đầu người.

## So với cách không cần công cụ

Trước khi cài, hãy so với cách đơn giản: cuối mỗi buổi, bảo trợ lý viết một tệp ghi chú ngắn trong kho mã, gồm quyết định, lý do và việc còn dở. Đầu buổi sau, trỏ nó đọc tệp đó. Cách này không có hook, không có tiến trình nền, không tự cập nhật, và cả nhóm xem được qua lịch sử git.

Đổi lại bạn phải nhớ làm, và tệp dễ phình to. Claude-Mem đáng giá khi phần “phải nhớ làm” chính là thứ bạn không làm được đều. Đây là **suy luận** của người viết, không phải phép đo.

## Một tuần dùng thử minh hoạ

Đoạn này là **suy luận** của người viết, dựng từ tài liệu để dễ hình dung, không phải kết quả chạy.

Hà phát triển một trang đặt lịch cho phòng khám nhỏ. Cô không muốn công cụ lạ chạm vào dữ liệu bệnh nhân, nên tạo một bản sao dự án chỉ có dữ liệu giả để thử. Trước khi cài, cô ghi ra ba câu cần trả lời sau một tuần: trợ lý có đỡ hỏi lại không, ghi chú có đúng không, và hạn mức mô hình hao thêm bao nhiêu.

Thứ hai, cô cài, tắt thống kê, tắt tự cập nhật và không đăng ký đồng bộ. Phiên đầu không khác gì trước. Thứ ba, phiên mới mở ra với vài dòng mục lục: cách dự án xử lý múi giờ, một lỗi trùng lịch đã sửa. Trợ lý dùng đúng hai dòng ấy.

Thứ năm, cô thấy một ghi chú nói hàm gửi thư nhắc lịch “đã kiểm thử”. Thực tế cô mới chạy tay một lần. Cô sửa ghi chú. Nếu không đọc, tuần sau trợ lý có thể bỏ qua việc viết bài kiểm thử vì tin là đã có.

Cũng hôm đó, trợ lý định đọc lại một tệp lớn và nhận được dòng thời gian ghi chú thay vì nội dung. Cô đang cần xem mã thật, nên yêu cầu đọc theo từng đoạn, rồi tắt cổng đọc tệp cho dự án này.

Cuối tuần, cô trả lời ba câu. Trợ lý đỡ hỏi lại. Ghi chú đa số đúng, có một chỗ nói quá. Hạn mức hao thêm thì cô phải xem ở trang của nhà cung cấp, công cụ không tự cho cô một con số so sánh đủ tin. Cô quyết định giữ cho dự án thử, chưa đưa vào dự án thật cho tới khi nhóm thống nhất ai được đọc sổ.

## Nếu định đưa vào nhóm

Phần này cũng là **suy luận**. Với một người, rủi ro chủ yếu nằm trên máy của chính họ. Với một nhóm, nên viết ra vài quy tắc ngắn trước:

- **Phiên bản nào được dùng,** và ai quyết định nâng cấp, vì tự cập nhật bật sẵn.
- **Thống kê bật hay tắt,** đặt giống nhau trên mọi máy.
- **Dữ liệu nào không được vào phiên,** ví dụ khoá truy cập và thông tin khách hàng.
- **Ghi chú được giữ bao lâu** và xoá thế nào khi một người rời nhóm.
- **Đồng bộ đám mây** chỉ bật sau khi người phụ trách dữ liệu đồng ý.

Một trang giấy với năm dòng này tốn ít công hơn nhiều so với việc gỡ rối sau khi một đoạn ghi chú nhạy cảm đã nằm trên máy của nhiều người, hoặc đã đồng bộ lên dịch vụ ngoài. Nếu nhóm chưa sẵn sàng viết ra, đó cũng là dấu hiệu chưa nên cài.

## Phản biện

- **Ghi chú có thể sai.** Người ghi chú là mô hình; một kết luận sai được lưu lại sẽ quay lại ở phiên sau như sự thật (**suy luận**).
- **Ghi nhớ cũ có thể lỗi thời.** Mã đổi, ghi chú vẫn còn. Cổng đọc tệp chỉ xét tệp có đổi hay không, không xét kết luận còn đúng không.
- **Bề mặt rủi ro rộng.** Hook ở gần như mọi sự kiện, một tiến trình nền, tự cập nhật.
- **Lợi ích chưa đo ở đây.** Người viết không chạy, nên không xác nhận được mức tiết kiệm token.
- **Lệnh giấu trong nội dung đọc.** Chữ trong tệp hay trang web lạ có thể lọt vào ghi chú rồi trở lại phiên sau. Đây là rủi ro chung của bộ nhớ agent, theo **suy luận** của người viết.

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử khi dự án kéo dài nhiều tuần, bạn làm một mình và chịu đọc lại sổ ghi chú. Không đáng khi việc ngắn và rời rạc, mã hay dữ liệu bị ràng buộc bảo mật, hoặc một tệp ghi chú viết tay trong kho đã đủ. Cách thử rẻ: bật một tuần trên một dự án phụ, xem lại ghi chú bằng trang xem trên máy, đếm ghi chú sai.

Một câu hỏi nên đặt cho nhóm trước khi dùng chung: ai được đọc sổ ghi chú của ai, và giữ bao lâu. Trả lời được thì hãy bật đồng bộ; chưa trả lời được thì để mọi thứ ở máy của từng người.

## Điều cần nhớ

- Nó ghi lại công việc và nhắc lại ở phiên sau.
- Trí nhớ có giá: lượt gọi mô hình thêm.
- Thống kê và tự cập nhật bật sẵn, tắt được.
- Cổng đọc tệp bật sẵn.
- Đọc lại ghi chú, đừng tin mù.

## Lưu ý

Bài đọc tệp ở commit `1bbfe6fc5c05` (24/12/2026), không cài, không chạy. Không phải khuyến nghị cài đặt. Giấy phép Apache 2.0 [S2]; số sao và fork lấy ngày 24/12/2026.

## Nguồn tham khảo

- [S1] [thedotmack/claude-mem — README.md, 2026](https://github.com/thedotmack/claude-mem/blob/1bbfe6fc5c05fc91106749d792babe6aed7ac441/README.md)
- [S2] [thedotmack/claude-mem — LICENSE, 2026](https://github.com/thedotmack/claude-mem/blob/1bbfe6fc5c05fc91106749d792babe6aed7ac441/LICENSE)
- [S3] [thedotmack/claude-mem — NOTICE, 2026](https://github.com/thedotmack/claude-mem/blob/1bbfe6fc5c05fc91106749d792babe6aed7ac441/NOTICE)
- [S4] [thedotmack/claude-mem — docs/public/configuration.mdx, 2026](https://github.com/thedotmack/claude-mem/blob/1bbfe6fc5c05fc91106749d792babe6aed7ac441/docs/public/configuration.mdx)
- [S5] [thedotmack/claude-mem — plugin/hooks/hooks.json, 2026](https://github.com/thedotmack/claude-mem/blob/1bbfe6fc5c05fc91106749d792babe6aed7ac441/plugin/hooks/hooks.json)
- [S6] [thedotmack/claude-mem — docs/public/file-read-gate.mdx, 2026](https://github.com/thedotmack/claude-mem/blob/1bbfe6fc5c05fc91106749d792babe6aed7ac441/docs/public/file-read-gate.mdx)
- [S7] [thedotmack/claude-mem — docs/public/telemetry.mdx, 2026](https://github.com/thedotmack/claude-mem/blob/1bbfe6fc5c05fc91106749d792babe6aed7ac441/docs/public/telemetry.mdx)
- [S8] [thedotmack/claude-mem — package.json, 2026](https://github.com/thedotmack/claude-mem/blob/1bbfe6fc5c05fc91106749d792babe6aed7ac441/package.json)
- [S9] [thedotmack/claude-mem — GitHub API (124.011 sao, 10.944 fork ngày 24/12/2026), 2026](https://github.com/thedotmack/claude-mem)
- [S10] [thedotmack/claude-mem — docs/public/auto-update.mdx, 2026](https://github.com/thedotmack/claude-mem/blob/1bbfe6fc5c05fc91106749d792babe6aed7ac441/docs/public/auto-update.mdx)
