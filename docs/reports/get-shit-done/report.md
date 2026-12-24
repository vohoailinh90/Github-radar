---
id: R23
title: GSD: đặc tả trước, rồi mới giao cho agent
topic: ky-thuat
date: 2026-12-24
---
# GSD: đặc tả trước, rồi mới giao cho agent

## Dành cho người mới

Đọc điều này trước: **kho này đã được lưu trữ**, không còn phát triển. README chỉ còn một thông báo: dự án tiếp tục ở `open-gsd/gsd-core` [S1], và GitHub đánh dấu kho là chỉ đọc [S9]. Bài này để hiểu **ý tưởng**, không phải để bạn cài từ đây. Lệnh và thông tin lấy từ tệp trong kho ở commit đã ghim; nhận định có ghi **suy luận** là của người viết. Người viết chưa cài, chưa chạy, và chưa đọc kho mới.

- **Là gì:** một khung chỉ dẫn cho trợ lý viết mã: làm rõ yêu cầu, lập kế hoạch theo giai đoạn, giao việc cho các agent có ngữ cảnh mới, rồi kiểm lại [S4].
- **Ý chính đáng học:** chất lượng tụt khi một phiên quá dài, nên chia việc cho ngữ cảnh mới và lưu trạng thái vào tệp [S4].
- **Cần cẩn thận:** ví dụ trong hướng dẫn chạy Claude Code với quyền bỏ qua hỏi [S3].
- **Giấy phép:** MIT, © 2025 Lex Christopherson [S2].

**Thử lần đầu, an toàn**

1. Đừng cài từ kho đã lưu trữ cho công việc thật.
2. Đọc `docs/USER-GUIDE.md` để nắm quy trình [S3].
3. Nếu muốn dùng, đọc kho mới và tự đánh giá nó như một phần mềm khác [S1].
4. Thử ý tưởng bằng tay: viết `PROJECT.md` và `ROADMAP.md` ngắn cho một việc nhỏ.

**Dấu hiệu đã hiểu:** bạn giải thích được vì sao mỗi giai đoạn nên chạy ở ngữ cảnh mới.

## Tóm tắt

GSD tự mô tả là hệ thống viết lại câu lệnh, quản ngữ cảnh và phát triển theo đặc tả [S4] [S7]. Thay vì một cuộc trò chuyện dài, nó lưu dự án, yêu cầu, lộ trình và trạng thái vào thư mục `.planning/`, rồi mỗi việc lớn do một agent mới đọc đúng phần cần [S4].

Kho ngừng ở commit ngày 31/05/2026 (`bdcaab2`). README nói dự án đã chuyển đi [S1].

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Khung đặc tả và điều phối agent cho Claude Code và các trợ lý khác [S4] |
| Trạng thái | Kho đã lưu trữ; chuyển sang `open-gsd/gsd-core` [S1] [S9] |
| Phiên bản trong tệp | 1.50.0-canary.0 [S7] |
| Giấy phép | MIT, © 2025 Lex Christopherson [S2] |
| Lệnh và agent | 67 tệp lệnh, 33 tệp agent (người viết đếm) |
| Quy mô | 1.854 tệp được git theo dõi (người viết đếm) |
| Độ phổ biến | 64.005 sao, 5.442 fork, đọc ngày 24/12/2026 [S9] |

Số sao là của kho cũ và không nói kho mới có tốt hay không.

## Vì sao dự án cũ vẫn đáng đọc

Đoạn này là **suy luận**. Ý tưởng làm việc theo đặc tả và giữ ngữ cảnh sạch không mất đi khi một kho dừng. Kho lưu trữ còn giữ tài liệu kiến trúc và hướng dẫn chi tiết, là nguồn học tốt về cách viết quy trình cho agent. Điều không nên làm là cài nó cho việc thật: không ai sửa lỗi hay vá bảo mật ở kho này nữa, và trợ lý lẫn công cụ nó đi cùng vẫn thay đổi.

## Vì sao đặc tả giúp, nói cho người mới

Đoạn này là kiến thức nền, người viết giải thích, không lấy từ kho. Khi bạn nói với trợ lý “làm trang đăng nhập”, có hàng chục quyết định không được nói ra: đăng nhập bằng gì, sai mấy lần thì khoá, quên mật khẩu xử lý thế nào, dữ liệu lưu ở đâu. Trợ lý sẽ chọn giúp, và chọn im lặng. Bạn chỉ phát hiện khi đọc mã, hoặc khi người dùng gặp lỗi.

Đặc tả là danh sách ngắn những điều phải đúng và những điều không làm. Viết ra thì buộc bạn quyết trước, khi sửa còn rẻ. Nó cũng cho bạn thước đo: lúc kiểm, bạn đối chiếu từng dòng thay vì hỏi cảm giác “trông được chưa”. Và khi mở phiên mới, trợ lý đọc đặc tả chứ không đoán lại từ đầu.

Cái giá là thời gian viết. Với việc một dòng thì viết đặc tả là lãng phí; với việc nhiều ngày thì không viết mới là lãng phí.

## Kiến trúc trong một hình

Tài liệu kiến trúc mô tả các lớp xếp chồng [S4].

1. **Lệnh:** tệp `commands/gsd/*.md` mà bạn gõ.
2. **Quy trình:** tệp điều phối đọc trạng thái, gọi agent, cập nhật trạng thái.
3. **Agent:** mỗi việc có một agent với ngữ cảnh mới.
4. **Công cụ dòng lệnh:** đọc ghi trạng thái.
5. **Tệp:** `.planning/` với Markdown và JSON.

Toàn bộ trạng thái là tệp, không cơ sở dữ liệu hay máy chủ [S4]. Người đọc được, git theo dõi được, và trạng thái sống qua lần xoá ngữ cảnh.

## Ngữ cảnh mới để chống “mục nát ngữ cảnh”

Nguyên tắc đầu tiên trong tài liệu: mỗi agent được gọi nhận một cửa sổ ngữ cảnh sạch, nhằm tránh chất lượng giảm khi cửa sổ đầy chữ tích luỹ [S4]. Nguyên tắc thứ hai: tệp điều phối phải mỏng, chỉ nạp ngữ cảnh, gọi agent, gom kết quả [S4].

Ví dụ (**suy luận**): sửa năm phần của một ứng dụng trong một phiên thì đến phần thứ năm trợ lý đã mang theo cả bốn phần trước. Chia cho năm agent, mỗi cái đọc đúng kế hoạch của phần mình, thì không. Cái giá là mỗi agent phải đọc lại nền tảng, tức thêm token.

## Một dự án đi qua sáu lệnh

Hướng dẫn đưa ví dụ một API kiểm chữ ký webhook [S3].

| Lệnh | Làm gì |
|---|---|
| `/gsd-new-project` | Hỏi ý tưởng, nghiên cứu, viết yêu cầu và lộ trình, chờ bạn duyệt |
| `/gsd-discuss-phase` | Chốt ý thích trước khi lập kế hoạch |
| `/gsd-plan-phase` | Nghiên cứu, lập và kiểm kế hoạch |
| `/gsd-execute-phase` | Thực thi, có thể song song |
| `/gsd-verify-work` | Người kiểm chấp nhận |
| `/gsd-ship` | Tạo pull request từ việc đã kiểm |

Điểm dừng cho người là lúc duyệt lộ trình và lúc kiểm chấp nhận. Ví dụ trong hướng dẫn ghi rõ lộ trình được duyệt trước khi viết dòng mã nào [S3].

## Một phiếu giai đoạn mẫu

Đoạn này là **suy luận**, một mẫu ngắn người viết dựng ra để tập, không phải định dạng của GSD.

- **Mục tiêu:** người dùng nhập tệp danh bạ, thấy trước dòng lỗi, rồi mới lưu.
- **Không làm:** đồng bộ hai chiều, nhập ảnh.
- **Phải đúng:** tệp 1.000 dòng xử lý xong; dòng sai được báo kèm số dòng; huỷ thì không có gì được lưu.
- **Cách kiểm:** một tệp mẫu có ba dòng sai, một bài test cho việc huỷ.
- **Câu còn mở:** trùng email thì ghi đè hay bỏ qua? (Người quyết, trước khi viết mã.)

Đưa phiếu này cho một phiên mới, nói chỉ làm đúng phiếu, và khi xong đối chiếu từng gạch. Nếu trợ lý tự thêm tính năng, hãy hỏi vì sao và thêm vào phần không làm.

## Cảnh báo về quyền

Ví dụ “dự án mới” trong hướng dẫn mở đầu bằng `claude --dangerously-skip-permissions` [S3]. Lựa chọn đó cho trợ lý chạy lệnh mà không hỏi.

Người viết **khuyên đừng dùng cờ này** trên máy có dữ liệu thật, khoá, hay quyền đẩy mã. Nếu muốn ít bị hỏi, chỉ làm trong máy ảo hay container bỏ được, không có khoá, và chỉ cho phép từng lệnh cần thiết. Đây là lời khuyên an toàn của người viết, không phải của dự án.

## Lớp canh tiêm lệnh

Kho có hai hook soát dấu hiệu tiêm lệnh: một chạy khi ghi vào `.planning/` [S5], một khi đọc tệp [S12]. Cả hai chỉ **cảnh báo, không chặn**, theo ghi chú ở đầu tệp, vì chặn sẽ làm tắc công việc hợp lệ.

Đây là bài học hay cho người mới (**suy luận**): tệp đọc từ ngoài có thể chứa câu ra lệnh cho trợ lý, và việc tóm gọn lịch sử có thể khiến nó trông như lời của bạn. Cảnh báo giúp, nhưng không thay được việc hạn chế quyền. Bộ mẫu dò cố định cũng không bắt được mọi cách viết.

## Cài đặt và cập nhật trong kho cũ

Tài liệu dùng `npx get-shit-done-cc@latest` để cài [S8]. Kho cũng có hook kiểm tra bản mới, gọi `npm view` cho gói đó [S6]. Vì kho đã lưu trữ mà gói trên npm có thể vẫn được cập nhật bởi người khác (**suy luận**, người viết chưa kiểm gói npm), đừng chạy lệnh `@latest` chỉ vì tài liệu cũ bảo vậy. Kiểm xem ai đang phát hành gói đó trước.

Lịch sử thay đổi ghi nhiều bản sửa lỗi; bản ổn định mới nhất có đề mục trong tệp là 1.42.1 ngày 15/05/2026, và một gọn hoá gộp 86 kỹ năng phẳng thành 6 bộ định tuyến để đỡ tốn ngữ cảnh [S10].

## Token và chi phí

Đoạn này là **suy luận**. Mỗi agent mới phải đọc nền tảng, kế hoạch và mã liên quan trước khi viết dòng nào. Nhiều agent chạy song song nghĩa là trả tiền nhiều lần cho phần đọc đó, và các bước nghiên cứu, kiểm kế hoạch còn thêm lượt gọi. Đổi lại là ít lạc đề và ít phải làm lại. Không có con số chung; người viết không đo. Với ngân sách hẹp, hãy chỉ dùng phần tài liệu và phiên mới, bỏ nghiên cứu song song, rồi thêm lại khi thấy thiếu. Ghi hoá đơn một tuần trước và sau sẽ cho bạn câu trả lời đúng hơn mọi lời quảng cáo.

## Nếu bạn đã cài rồi

Tài liệu bản cũ nêu lệnh gỡ dạng `npx get-shit-done-cc --claude --global --uninstall`, có biến thể cho các trợ lý khác [S8]. Hướng dẫn người dùng còn nhắc một tên gói khác, `@opengsd/get-shit-done-redux`, khi nói gỡ một hook [S3]. Hai tên gói khác nhau trong tài liệu là dấu hiệu nên kiểm: xem `~/.claude/settings.json` có hook nào của GSD, sao lưu tệp, gỡ, rồi đọc lại tệp đó xem còn sót không. Chạy `npx` nghĩa là tải và chạy mã mới từ npm, nên nếu không chắc ai phát hành, xoá tay các hook và tệp lệnh là cách ít rủi ro hơn (**suy luận**).

## Bảo mật khi còn hoạt động

Chính sách bảo mật xin báo lỗi riêng, hứa phản hồi trong 48 giờ, và liệt kê phạm vi gồm chạy mã tuỳ ý, lộ khoá, hỏng kế hoạch hay mã sinh ra [S11]. Cam kết đó viết cho lúc kho còn sống; sau khi lưu trữ, đừng kỳ vọng ai xử lý báo cáo ở đây.

## Học gì mang theo

Đoạn này là **suy luận**.

- Viết ý định, yêu cầu và lộ trình ngắn vào tệp trong dự án trước khi giao việc.
- Mỗi việc đủ lớn một ngữ cảnh mới, chỉ nạp phần cần.
- Duyệt kế hoạch trước khi viết mã; kiểm kết quả sau.
- Coi nội dung từ ngoài là không đáng tin.
- Ghim phiên bản công cụ; đừng tải bản mới nhất mà không biết ai phát hành.

Bạn làm được phần lớn những điều này không cần khung nào, chỉ bằng vài tệp Markdown và thói quen mở phiên mới.

## Đọc kho lưu trữ sao cho có ích

Đoạn này là **suy luận**. Một kho dừng vẫn dạy được nhiều nếu đọc đúng thứ tự: bắt đầu từ tài liệu kiến trúc để hiểu các lớp, rồi một tệp lệnh, một tệp quy trình và một tệp agent nó gọi. Theo dõi một lệnh từ đầu đến cuối cho thấy cách chuyển trạng thái giữa các phiên qua tệp. Sau đó xem lịch sử thay đổi để biết dự án đã sửa những lỗi gì: những lỗi đó chính là chỗ quy trình agent hay hỏng, ví dụ ghi đè trạng thái hay chọn sai đường dẫn. Cuối cùng, chép ý tưởng, đừng chép mã: phần mã gắn với phiên bản công cụ của thời đó.

Một cách học khác là so sánh với chính việc của bạn. Chọn một tính năng bạn từng làm với trợ lý mà bị sửa đi sửa lại, rồi hỏi: nếu trước đó có một phiếu nêu điều phải đúng và điều không làm, vòng nào sẽ biến mất? Câu trả lời cho biết bạn cần đặc tả ở đâu, và ở đâu nó chỉ làm chậm. Người mới thường thấy rằng phần “không làm” mới là phần giá trị nhất, vì trợ lý hay thêm những thứ chẳng ai yêu cầu.

Cũng nên nhớ điều kho lưu trữ không cho biết: nó không nói khung này tạo ra mã tốt hơn bao nhiêu so với một trợ lý được nhắc rõ ràng. Muốn biết thì chỉ có cách thử cùng một việc hai lối và so số lỗi, số vòng sửa, số token.

Đọc xong, hãy viết ra ba dòng: ý nào bạn sẽ dùng ngay, ý nào cần thử trước, ý nào bỏ. Ghi ngày vào đó để sau này xem lại, vì cách làm việc với agent đổi nhanh và điều đúng hôm nay có thể thừa vào năm sau.

Và nếu nhóm bạn nhiều người, hãy thống nhất chỗ để phiếu, ai duyệt và khi nào xoá phiếu cũ. Đặc tả không ai dọn sẽ sớm nói điều khác với mã, và lúc đó nó gây hại hơn là giúp.

## Phản biện

- **Đã lưu trữ:** không sửa lỗi, không vá.
- **Chi phí token:** nghiên cứu và agent song song tốn nhiều; người viết không đo.
- **Phức tạp:** hàng chục lệnh và agent khó nắm với người mới.
- **Chưa có số đo chất lượng** mà người viết thấy được trong tệp đã đọc.
- **Kho mới chưa được đọc** nên bài không nói gì về nó.

## Khi nào đáng dùng

Phần này là **suy luận**. Đọc để học cách tổ chức công việc: đáng. Cài từ kho này cho sản phẩm: không. Nếu định dùng kho tiếp nối, hãy đọc giấy phép, tệp cài đặt và hook của nó như một dự án hoàn toàn mới.

## Điều cần nhớ

- Kho `gsd-build/get-shit-done` đã lưu trữ.
- Ý tưởng đáng giữ: đặc tả trước, ngữ cảnh mới, người duyệt.
- Đừng bỏ qua quyền trên máy thật.
- Đừng chạy `@latest` khi chưa biết ai phát hành.

## Lưu ý

Bài đọc tệp ở commit `bdcaab2c752d` (31/05/2026), không cài, không chạy, không đọc `open-gsd/gsd-core`. Không phải khuyến nghị cài đặt. Giấy phép MIT [S2]; số sao và fork lấy ngày 24/12/2026.

## Nguồn tham khảo

- [S1] [gsd-build/get-shit-done — README.md, 2026](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/README.md)
- [S2] [gsd-build/get-shit-done — LICENSE, 2026](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/LICENSE)
- [S3] [gsd-build/get-shit-done — docs/USER-GUIDE.md, 2026](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/docs/USER-GUIDE.md)
- [S4] [gsd-build/get-shit-done — docs/ARCHITECTURE.md, 2026](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/docs/ARCHITECTURE.md)
- [S5] [gsd-build/get-shit-done — hooks/gsd-prompt-guard.js, 2026](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/hooks/gsd-prompt-guard.js)
- [S6] [gsd-build/get-shit-done — hooks/gsd-check-update-worker.js, 2026](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/hooks/gsd-check-update-worker.js)
- [S7] [gsd-build/get-shit-done — package.json, 2026](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/package.json)
- [S8] [gsd-build/get-shit-done — README.pt-BR.md, 2026](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/README.pt-BR.md)
- [S9] [gsd-build/get-shit-done — GitHub API (64.005 sao, 5.442 fork, kho đã lưu trữ, ngày 24/12/2026), 2026](https://github.com/gsd-build/get-shit-done)
- [S10] [gsd-build/get-shit-done — CHANGELOG.md, 2026](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/CHANGELOG.md)
- [S11] [gsd-build/get-shit-done — SECURITY.md, 2026](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/SECURITY.md)
- [S12] [gsd-build/get-shit-done — hooks/gsd-read-injection-scanner.js, 2026](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/hooks/gsd-read-injection-scanner.js)
