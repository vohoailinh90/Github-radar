---
id: R28
title: i-have-adhd: bắt trợ lý nói việc trước
topic: ky-thuat
date: 2026-12-24
---
# i-have-adhd: bắt trợ lý nói việc trước

## Dành cho người mới

**Vài từ dùng trong bài:** agent là trợ lý AI có thể tự làm một số việc trên máy bạn, như đọc tệp hay chạy lệnh. Kỹ năng (skill) là một tệp chỉ dẫn để trợ lý đọc và làm theo.

Bạn hỏi trợ lý cách sửa một lỗi, và nhận về lời khen câu hỏi, bối cảnh, ba hướng đi, một lời nhắc ngoài lề và câu chúc. Việc cần làm nằm ở đâu đó giữa. i-have-adhd là một kỹ năng đổi hình dạng câu trả lời: **hành động trước**, các bước đánh số, không lời dạo đầu, không câu kết xã giao [S1] [S2].

- **Là gì:** tệp hướng dẫn mười quy tắc, kèm hook tuỳ chọn để luôn bật [S1] [S4].
- **Cho ai:** tác giả viết cho người đọc có ADHD; người viết bài này suy luận nó cũng hợp với người hay đọc lướt.
- **Giấy phép:** MIT, © 2026 Ayoub Ghriss [S3].

**Đây không phải công cụ y tế** và không chẩn đoán hay điều trị ADHD. Bài đọc tệp ở commit đã ghim; chỗ ghi **suy luận** là của người viết. Người viết chưa cài và chưa chạy.

**Thử lần đầu**

1. Đọc `SKILL.md` trước; nó ngắn [S2].
2. Cài theo `INSTALL.md` cho công cụ bạn dùng [S6].
3. Gõ `/i-have-adhd` rồi hỏi một việc nhiều bước [S2].
4. Muốn tắt thì nói “stop adhd mode” hoặc “normal mode” [S2].

**Dấu hiệu thành công:** dòng đầu của câu trả lời là một việc bạn làm được ngay.

## Tóm tắt

Kỹ năng không chạy tự động: tệp ghi `disable-model-invocation: true`, nên bạn gọi nó bằng tay, và một khi bật thì giữ cho cả phiên [S2]. Muốn lúc nào cũng bật, bạn tạo một tệp đánh dấu (tệp cờ). Mỗi lần mở phiên, một chương trình nhỏ gọi là hook thấy tệp này sẽ tự nạp toàn bộ quy tắc [S4].

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Kỹ năng định hình câu trả lời [S1] [S2] |
| Gọi | Bằng tay, hoặc hook luôn bật tuỳ chọn [S2] [S4] |
| Giấy phép | MIT, © 2026 Ayoub Ghriss [S3] |
| Quy mô | 90 tệp được git theo dõi (người viết đếm) |
| Đánh giá | Có bộ chấm kèm kho [S5] |
| Phổ biến | 67.644 sao, 3.997 fork, đọc ngày 24/12/2026 [S8] |

## Vấn đề nó nhắm tới

Tệp kỹ năng nêu năm điều về cách người đọc ADHD tiếp nhận: trí nhớ làm việc hẹp; biết đáp án không phải là làm; bắt đầu là bước khó nhất; ước lượng mơ hồ nghe như nhau; tiến bộ không nhìn thấy thì như không có [S2]. README ghi nó dựa lỏng theo cuốn *The Adult ADHD Tool Kit* của J. Russell Ramsay và Anthony L. Rostain, áp dụng cho cách mô hình trả lời chứ không phải cách người tổ chức ngày sống [S1]. Người viết không kiểm cuốn sách đó.

Kỹ năng trong agent, tiếng Anh gọi là skill, chỉ là một tệp chỉ dẫn mà trợ lý đọc khi được gọi. Nó không thêm khả năng mới cho mô hình; nó đổi cách mô hình trình bày. Vì vậy đừng kỳ vọng nó làm câu trả lời đúng hơn về sự kiện. Một câu trả lời ngắn mà sai vẫn sai, và còn dễ làm người đọc tin hơn vì trông chắc chắn (suy luận). Với việc quan trọng, vẫn kiểm nguồn và chạy thử như thường.

## Mười quy tắc

README liệt kê [S1]:

1. Mở bằng hành động tiếp theo.
2. Việc nhiều bước thì đánh số.
3. Kết bằng một bước cụ thể.
4. Dẹp chuyện ngoài lề.
5. Nhắc lại đang ở đâu mỗi lượt.
6. Ước lượng thời gian bằng con số.
7. Cho thấy cái đã xong.
8. Nói về lỗi một cách bình thản.
9. Giới hạn danh sách 5 mục.
10. Không mở bài, không tóm lại, không câu kết.

Tệp kỹ năng cho ví dụ tệ và tốt cho từng điều: thay vì “việc này tốn chút công”, nói “khoảng 15 phút nếu đã có test, một buổi chiều nếu chưa” [S2].

Trong mười điều, ba điều đầu làm nên phần lớn khác biệt mà người viết hình dung (suy luận). Mở bằng hành động giúp bạn khỏi phải lọc. Đánh số giúp bạn dừng giữa chừng rồi quay lại đúng chỗ. Kết bằng một bước nhỏ, làm được trong khoảng hai phút, hạ rào bắt đầu: “mở tệp ra” dễ làm hơn “refactor lại phần đăng nhập”. Tệp kỹ năng cũng đặt đúng mốc hai phút đó cho bước kết [S2].

Điều số năm, nhắc lại đang ở đâu, hợp với việc kéo dài nhiều lượt. Thay vì “xong, làm tiếp nhé?”, trợ lý nói đã xong bước ba trên năm, bảng đã đổi, tiếp theo là điền cột mới [S2]. Nếu công cụ có danh sách việc, kỹ năng bảo dùng nó thay vì kể lại cả kế hoạch bằng văn xuôi [S2].

## Một ví dụ trước và sau

README đưa một câu trả lời dài kể lể về luồng xác thực, rồi bản sửa: một dòng “sửa tệp ở dòng 42”, ba bước đánh số và câu “dán dòng lỗi đầu tiên nếu có” [S1]. Người đọc không phải tìm việc cần làm trong đoạn văn.

Áp vào việc không phải lập trình (suy luận): hỏi “làm sao xin nghỉ phép”, câu trả lời tốt bắt đầu bằng việc mở mẫu đơn ở đâu, rồi ba bước, rồi nói bước nào cần sếp duyệt. Lịch sử chính sách nghỉ phép để sau, nếu được hỏi.

Thử tự viết lại một câu trả lời cho quen tay. Câu gốc: “Có nhiều cách để sao lưu ảnh, tuỳ nhu cầu; trước tiên bạn nên cân nhắc dung lượng, rồi chi phí, ngoài ra cũng nên nghĩ đến bảo mật.” Bản theo quy tắc: bước một, cắm ổ cứng ngoài; bước hai, chép thư mục ảnh sang; bước ba, mở thử vài ảnh ở ổ mới. Khoảng 20 phút, lâu hơn nếu ảnh rất nhiều. Việc tiếp theo: tìm cái ổ cứng. Phần về dịch vụ đám mây để thành một câu hỏi riêng khi bạn cần (ví dụ do người viết đặt ra).

## Khi nào phá lệ

Đây là phần cho thấy tác giả đã nghĩ kỹ [S2]:

- Bạn xin giải thích thì giải thích đầy đủ, vẫn không mở bài, không kết thừa.
- Sắp làm việc phá huỷ như xoá tệp, ép đẩy, xoá bảng: **hỏi trước**. An toàn thắng ngắn gọn.
- Ba lượt liền vẫn lỗi: ngừng sửa, nêu giả định có thể sai, hỏi một câu chẩn đoán.
- Yêu cầu mơ hồ thật: một câu hỏi ngắn tốt hơn đoán.
- Nếu theo đúng quy tắc mà câu trả lời mất điều bạn cần, ưu tiên nội dung, chỉ giữ cách trình bày ở mức có thể.
- Trong agent, chỉ dẫn hệ thống đứng trên kỹ năng.

Giới hạn 5 mục chỉ là cách trình bày. Khi cần đầy đủ, trợ lý không được bỏ bớt mục có liên quan [S2].

## Kiểm trước khi gửi

Kỹ năng yêu cầu tự xoá: câu đầu báo trước việc sắp làm, câu cuối hỏi “còn gì nữa không” hoặc tóm lại, chuyện “nhân tiện”, trạng từ rào đón rỗng và thành ngữ bóng bẩy [S2]. Lưu ý nó dặn giữ lời rào đón mang sự không chắc chắn thật, vì xoá đi là chế ra sự tự tin [S2].

Phép thử cuối rất hữu dụng: chỉ đọc dòng đầu và dòng cuối, người đọc có biết việc tiếp theo và chuyện vừa xảy ra không [S2]? Bạn dùng được phép thử này cho chính email của mình.

Một điểm mới người dùng hay bỏ lỡ: kỹ năng phân biệt việc của người đọc và việc của agent. Trong công cụ agent, nó dặn cứ làm thay vì hỏi “bạn muốn tôi làm không”, và ước lượng thời gian nhắm vào người thực hiện [S2]. Nghĩa là câu trả lời ngắn không đồng nghĩa với việc trợ lý đẩy hết việc sang bạn.

## Hook luôn bật

Hook chạy khi mở, tiếp tục, xoá hay nén phiên [S7]. Đọc mã cho thấy: không có tệp `.i-have-adhd-always` thì thoát ngay; có thì đọc `SKILL.md` cạnh kịch bản, bỏ phần đầu và in ra làm ngữ cảnh; lỗi gì cũng thoát êm [S4]. Người viết không thấy lệnh mạng trong tệp này.

Cái giá (suy luận): toàn bộ quy tắc vào ngữ cảnh mỗi phiên, tốn một ít token, và áp lên cả những việc cần dài. Nếu bạn thấy câu trả lời bị cụt, xoá tệp cờ; thông báo hook cũng ghi đường dẫn [S4].

Một chú ý khi cài: README gợi ý dán vào trợ lý câu bảo nó cài và làm theo `AGENTS.md` của kho [S1]. Tiện, nhưng là giao quyền cho chỉ dẫn từ ngoài; nên tự làm theo `INSTALL.md` hoặc đọc trước (suy luận).

Cách kiểm hook trên máy mình (suy luận): sau khi tạo tệp cờ, mở phiên mới và xem thông báo có dòng kiểm cờ không, rồi hỏi một câu bình thường xem câu trả lời có đổi không. Muốn tắt trong phiên thì nói câu tắt; muốn tắt hẳn thì xoá tệp. Nếu dùng nhiều công cụ, lưu ý mỗi công cụ có thể tìm tệp cờ ở một thư mục khác nhau, như mã cho thấy với Copilot [S4]. Khi gỡ plugin, kiểm xem tệp cờ còn sót không.

## Đánh giá kèm kho

Nói gọn: dự án tự chấm thì điểm tăng và lỗi nặng (họ gọi là lỗi chặn) giảm, nhưng vì còn lỗi nặng nên chưa đạt chuẩn phát hành của chính họ.

Kho có kết quả một lần chạy: 14 tình huống, 3 lượt mỗi tình huống, điểm có trọng số tăng từ 4,045 lên 4,473; lỗi chặn giảm từ 7 còn 3, nhưng **cổng phát hành trượt** vì vẫn còn lỗi chặn [S5]. Tác giả ghi cả trường hợp kỹ năng thua và điểm yếu của cổng, đó là điểm cộng về trung thực.

Giới hạn (suy luận): giám khảo là cùng một mô hình; số tình huống nhỏ; chạy ngày 02/08/2026 với một mô hình cụ thể, mô hình khác có thể khác [S5]. Đừng coi đây là bằng chứng nó giúp người có ADHD làm việc tốt hơn; nó đo chất lượng câu trả lời theo thang của dự án.

Muốn tự đánh giá, lấy năm câu hỏi thật bạn từng hỏi, chạy hai lần, có và không có kỹ năng, rồi chấm: bao lâu thì bắt tay làm được, có phải hỏi lại không, có thiếu thông tin nào không. Năm câu không phải nghiên cứu, nhưng đủ để biết nó hợp với bạn hay không. Nếu bản ngắn hay thiếu cảnh báo quan trọng, đó là lý do đủ để tắt hoặc sửa quy tắc.

## Dùng cho chính mình

Đoạn này là **suy luận**. Mười quy tắc cũng là cách viết tin nhắn cho đồng nghiệp: nói việc cần họ làm trước, hạn khi nào, rồi mới giải thích. Một tin ba dòng được trả lời nhanh hơn một đoạn dài.

Ví dụ: “Cần anh duyệt báo giá trước 3 giờ chiều nay. Tệp đính kèm, chỉ xem trang 2. Nếu không duyệt được, nhắn em số cần sửa.” Người nhận biết việc, hạn và cách trả lời, không phải đọc lại.

Nếu bạn hay bị phân tâm, thử để một danh sách “để sau” bên cạnh: ý ngoài lề ghi vào đó thay vì chen vào việc đang làm. Đây là mẹo chung, không phải lời khuyên trị liệu.

## Chỉnh theo ý mình

README mời bạn fork, sửa tệp kỹ năng rồi cài bản của mình; phải gỡ bản gốc trước vì trùng tên chợ plugin [S1]. Ví dụ có người muốn tối đa 7 mục, hay muốn giữ một câu chào khi trợ lý viết thư cho khách. Sửa xong hãy đọc lại để quy tắc không chỏi nhau, và ghi lại vì sao đổi (suy luận).

## Với tiếng Việt

Quy tắc viết bằng tiếng Anh nhưng nói về hình dạng câu trả lời, nên người viết suy luận rằng trợ lý vẫn áp được khi bạn hỏi bằng tiếng Việt. Chưa thử. Các câu bị cấm được liệt kê bằng tiếng Anh, vì vậy câu khách sáo tiếng Việt như “rất vui được hỗ trợ bạn” có thể vẫn lọt. Nếu thấy, nhắc thẳng trong câu hỏi hoặc thêm vào bản fork của bạn.

## Phản biện

- **Ngắn quá có thể mất bối cảnh**, nhất là người mới cần hiểu vì sao.
- **ADHD rất khác nhau**; một bộ quy tắc không hợp mọi người (suy luận).
- **Ước lượng thời gian** bịa ra còn tệ hơn không có; hãy nghi các con số phút.
- **Tên gợi y tế** có thể làm người ta kỳ vọng quá.
- **Bằng chứng** nhỏ và do dự án tự chạy [S5].

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử nếu bạn thấy câu trả lời của trợ lý dài và khó bắt đầu, hay làm việc nhiều bước bị ngắt quãng. Không cần khi bạn học một chủ đề mới và muốn được dẫn dắt; lúc đó nói “giải thích cho tôi”.

Nên xem lại lựa chọn sau vài tuần. Thói quen đọc của bạn đổi, công cụ cũng đổi, và một quy tắc từng giúp có thể trở nên gò bó. Ghi lại những lần câu trả lời bị cụt hay thiếu cảnh báo, vì đó là dữ liệu thật để quyết định giữ, sửa hay gỡ. Nếu cả nhóm dùng chung, hỏi từng người thay vì đoán: người thích ngắn và người cần bối cảnh có thể ngồi cạnh nhau, và mỗi người nên được chọn cách mình đọc. Không ai phải bật kỹ năng chỉ vì đồng nghiệp bật.

## Điều cần nhớ

- Việc cần làm ở dòng đầu.
- Phá lệ khi nguy hiểm: hỏi trước khi xoá.
- Hook luôn bật là tuỳ chọn, tắt bằng cách xoá tệp cờ.
- Không phải công cụ y tế.

Một cách dùng nhẹ nhàng: không cài gì, chỉ thêm vào câu hỏi “cho tôi bước đầu tiên trước, đánh số, không mở bài”. Nếu như vậy đã đủ, bạn không cần thêm plugin nào (suy luận).

## Lưu ý

Mọi nhận định về lợi ích ở đây dựa trên tài liệu của dự án và suy luận của người viết, không phải trên phép đo với người dùng. Dự án đổi nhanh, tên lệnh và đường cài có thể khác ở bản mới hơn; hãy đối chiếu tài liệu của bản bạn cài trước khi làm theo. Nếu một lệnh trong bài không chạy, đọc tệp hướng dẫn trong kho thay vì đoán.

Đây không phải lời khuyên y tế. Nếu bạn nghĩ mình có ADHD hoặc khó khăn kéo dài ảnh hưởng công việc và cuộc sống, hãy gặp bác sĩ hoặc chuyên gia sức khoẻ tâm thần. Bài đọc tệp ở commit `658a9d0ff51e` (10/12/2026), không cài, không chạy. Số sao và fork lấy ngày 24/12/2026 [S8]. Chính sách bảo mật của dự án chỉ vá bản mới nhất ở nhánh chính; đừng đăng chi tiết lỗ hổng công khai [S9].

## Nguồn tham khảo

- [S1] [ayghri/i-have-adhd — README.md, 2026](https://github.com/ayghri/i-have-adhd/blob/658a9d0ff51e087300d864d8fa3569426337f997/README.md)
- [S2] [ayghri/i-have-adhd — skills/i-have-adhd/SKILL.md, 2026](https://github.com/ayghri/i-have-adhd/blob/658a9d0ff51e087300d864d8fa3569426337f997/skills/i-have-adhd/SKILL.md)
- [S3] [ayghri/i-have-adhd — LICENSE, 2026](https://github.com/ayghri/i-have-adhd/blob/658a9d0ff51e087300d864d8fa3569426337f997/LICENSE)
- [S4] [ayghri/i-have-adhd — hooks/always-on.mjs, 2026](https://github.com/ayghri/i-have-adhd/blob/658a9d0ff51e087300d864d8fa3569426337f997/hooks/always-on.mjs)
- [S5] [ayghri/i-have-adhd — evals/RESULTS.md, 2026](https://github.com/ayghri/i-have-adhd/blob/658a9d0ff51e087300d864d8fa3569426337f997/evals/RESULTS.md)
- [S6] [ayghri/i-have-adhd — INSTALL.md, 2026](https://github.com/ayghri/i-have-adhd/blob/658a9d0ff51e087300d864d8fa3569426337f997/INSTALL.md)
- [S7] [ayghri/i-have-adhd — hooks/hooks.json, 2026](https://github.com/ayghri/i-have-adhd/blob/658a9d0ff51e087300d864d8fa3569426337f997/hooks/hooks.json)
- [S8] [ayghri/i-have-adhd — GitHub API (67.644 sao, 3.997 fork, ngày 24/12/2026), 2026](https://github.com/ayghri/i-have-adhd)
- [S9] [ayghri/i-have-adhd — SECURITY.md, 2026](https://github.com/ayghri/i-have-adhd/blob/658a9d0ff51e087300d864d8fa3569426337f997/SECURITY.md)
