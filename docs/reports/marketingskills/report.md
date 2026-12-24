---
id: R29
title: Marketing Skills: bộ kỹ năng tiếp thị cho agent
topic: ky-thuat
date: 2026-12-24
---
# Marketing Skills: bộ kỹ năng tiếp thị cho agent

## Dành cho người mới

**Vài từ dùng trong bài:** agent là trợ lý AI có thể tự làm một số việc trên máy bạn, như đọc tệp hay chạy lệnh. Kỹ năng (skill) là một tệp chỉ dẫn để trợ lý đọc và làm theo.

Trợ lý lập trình viết mã giỏi nhưng khi bạn hỏi “trang này sao không ai mua”, câu trả lời thường chung chung. Marketing Skills là một kho các tệp chỉ dẫn, mỗi tệp một việc tiếp thị, để agent làm có bài bản hơn [S1].

- **Là gì:** 53 thư mục kỹ năng (người viết đếm) cùng các hướng dẫn nối công cụ và kịch bản dòng lệnh [S1] [S4] [S5].
- **Cho ai:** người làm sản phẩm, người sáng lập, người làm tiếp thị có dùng công cụ agent [S1].
- **Giấy phép:** MIT, © 2025 Corey Haines [S2].

Bài đọc tệp ở commit đã ghim; chỗ ghi **suy luận** là của người viết. Người viết chưa cài, chưa chạy, chưa gọi API nào.

**Thử lần đầu**

1. Cài **một** kỹ năng: `npx skills add coreyhaines31/marketingskills --skill copywriting` [S1].
2. Mở một trang giới thiệu của bạn, không chứa dữ liệu khách.
3. Hỏi: “Đề xuất ba tiêu đề và nói vì sao, chỉ dùng sự thật trên trang.”
4. Chưa nối tài khoản quảng cáo hay gửi thư gì.

**Dấu hiệu thành công:** câu trả lời hỏi thêm về khách hàng và chỉ dùng điều bạn đã viết.

## Tóm tắt

README mô tả đây là các kỹ năng cho việc như tối ưu chuyển đổi, viết quảng cáo, SEO, phân tích và tăng trưởng, chạy với Claude Code, Codex, Cursor, Windsurf và agent khác hỗ trợ kỹ năng [S1]. Kỹ năng `product-marketing` là nền: các kỹ năng khác đọc nó trước để hiểu sản phẩm và khách [S1] [S3].

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Bộ kỹ năng tiếp thị cho agent [S1] |
| Số kỹ năng | 53 thư mục (người viết đếm) [S1] |
| Giấy phép | MIT, © 2025 Corey Haines [S2] |
| Quy mô | 957 tệp được git theo dõi (người viết đếm) |
| Tài trợ | 8 đối tác trả phí, có công bố [S6] [S1] |
| Phổ biến | 68.237 sao, 10.226 fork, đọc ngày 24/12/2026 [S8] |

## Vài từ cần biết trước

Người mới làm tiếp thị sẽ gặp mấy từ trong kho này; đây là giải thích của người viết. **Chuyển đổi** là việc người xem làm điều bạn mong: đăng ký, mua, đặt lịch. **SEO** là làm cho trang dễ được tìm thấy. **Định vị** là câu trả lời cho “sản phẩm này dành cho ai và khác gì lựa chọn kia”. **Khách lý tưởng** là mô tả nhóm người được lợi nhất, đủ cụ thể để bạn biết tìm họ ở đâu. **Thử A/B** là cho hai nhóm người xem hai phiên bản rồi so kết quả.

Đừng lo nếu chưa biết hết. Câu hỏi đầu tiên đáng trả lời rất đời thường: ai đang gặp vấn đề gì, và hiện họ đang giải quyết bằng cách nào. Không kỹ năng nào thay được việc nói chuyện với vài khách thật.

## Tệp bối cảnh sản phẩm

Đây là ý hay nhất của kho. Kỹ năng nền giúp bạn viết một tài liệu ngắn về sản phẩm, khách lý tưởng, định vị, đối thủ, lời khách hay nói và giọng thương hiệu, lưu ở `.agents/product-marketing.md` [S3]. Nó có thể tự phác bản đầu từ mã và trang giới thiệu, rồi bạn sửa; mỗi lần sửa lớn thì tăng phiên bản và ghi nhật ký [S3].

Vì sao đáng (suy luận): không có nó, mỗi lần hỏi bạn lại kể từ đầu, và câu trả lời lệch nhau. Có nó, mọi kỹ năng nói cùng một người về cùng một khách.

Cảnh báo (suy luận): bản tự phác từ mã nói điều **bạn định làm**, chưa chắc điều khách nghĩ. Đánh dấu câu nào là giả định, câu nào là lời khách thật. Đừng để tệp này chứa dữ liệu cá nhân khách hàng; nó nằm trong kho mã và dễ bị đẩy lên mạng.

Đại lý làm nhiều khách thì có thể tách mỗi khách một thư mục; khi có nhiều mà không nêu tên, kỹ năng bảo hỏi lại [S3].

Một ví dụ dựng lại cho dễ hình dung (người viết đặt ra). Một quán làm bánh bán đặt trước. Tệp ghi: khách là người bận, mua cho sinh nhật; lời họ hay nói là “sợ không kịp”; đối thủ là tiệm gần nhà; giọng thân mật. Khi xin tiêu đề, trợ lý có cơ sở để nói về giao đúng giờ thay vì khen bánh ngon chung chung. Chưa có tệp, nó chỉ đoán.

## Có những gì

| Nhóm | Ví dụ kỹ năng |
|---|---|
| Tìm kiếm và nội dung | seo-audit, ai-seo, content-strategy [S1] |
| Chuyển đổi | cro, signup, onboarding, paywalls [S1] |
| Nội dung và chữ | copywriting, copy-editing, emails, social [S1] |
| Trả phí và đo lường | ads, ab-testing, analytics, attribution [S1] |
| Bán hàng và ra mắt | pricing, launch, prospecting, revops [S1] |
| Chiến lược | customer-research, marketing-plan [S1] |

Mỗi kỹ năng có mục liên quan để chuyển tiếp nhau, ví dụ viết chữ nối với tối ưu chuyển đổi và thử A/B [S1]. Đừng cài hết ngay: nhiều kỹ năng cùng lúc làm agent khó chọn và tốn ngữ cảnh (suy luận).

Cách chọn kỹ năng đầu tiên (suy luận): nhìn việc đang tắc. Có người vào trang mà không mua thì thử `cro` và `copywriting`. Không ai vào thì `seo-audit` hay `content-strategy`. Khách bỏ sau khi mua thì `churn-prevention`. Chưa biết khách là ai thì bắt đầu ở `customer-research` và tệp bối cảnh, đừng vội viết quảng cáo. Chọn một việc, làm xong một vòng, rồi mới thêm.

## Một kỹ năng trông thế nào

Lấy `cold-email`, viết thư chào hàng cho doanh nghiệp chưa quen. Nó bảo đọc tệp bối cảnh trước, hỏi người nhận, mục tiêu, giá trị, bằng chứng và tín hiệu nghiên cứu, rồi viết như đồng nghiệp ngang hàng; thư đầu nhắm 35–50 chữ, tối đa 75 [S7]. Nó dẫn một thống kê của một bên thứ ba cho con số đó; người viết không kiểm [S7]. Mô tả còn dặn gửi từ tên miền phụ và kiểm danh sách trước [S7].

**Suy luận:** đây là kiến thức nghề được nén lại, có ích để làm nháp. Nhưng “quy tắc hay” trong tiếp thị phụ thuộc ngành, thị trường và thời điểm. Con số trong tệp là điểm xuất phát để thử, không phải luật.

Một điểm đáng học ngay cả khi không dùng kho: mỗi kỹ năng nên trả lời được nó cần biết gì trước khi khuyên. Tệp thư lạnh làm việc đó bằng danh sách câu hỏi [S7]. Bạn có thể áp cùng ý vào mọi yêu cầu cho trợ lý: nêu người nhận, điều muốn đạt, bằng chứng đang có, và điều không được hứa. Câu trả lời sẽ cụ thể hơn hẳn (suy luận).

## Nối công cụ và khoá

“Khoá” ở đây là mã bí mật cho phép công cụ vào tài khoản của bạn. Tệp `tools/SETUP.md` dặn [S4]:

- Chỉ nối công cụ bạn chọn, mỗi lần một cái.
- Không xin quyền thừa.
- Cất khoá trong trình quản lý bí mật, hoặc tệp `.env.marketing` chỉ mình bạn đọc được.
- Không in khoá ra và không dán vào khung chat.
- Bắt đầu bằng việc chỉ xem, ở môi trường thử.

Kho có nhiều kịch bản Node một tệp, không cần cài thư viện, gọi các nền tảng như quảng cáo, phân tích và gửi thư; có `--dry-run` để xem yêu cầu mà không gửi, khoá được che [S5].

Đây là chỗ rủi ro thật sự (suy luận): một kịch bản gửi thư hay sửa chiến dịch làm được việc **không rút lại được** — thư đã đi, tiền đã tiêu. Cách an toàn:

- Cấp khoá chỉ đọc trước.
- Chạy `--dry-run` rồi tự đọc yêu cầu.
- Mọi lệnh gửi, đăng, chi tiền phải do người duyệt.
- Đặt trần chi ở nền tảng quảng cáo, không chỉ trong lời dặn.

Sự khác nhau giữa đọc và ghi nên rõ với bạn trước khi cấp quyền. Đọc báo cáo quảng cáo thì sai lắm là hiểu nhầm số; ghi thì có thể tạm dừng chiến dịch đang lãi, đổi ngân sách, hay gửi thư cho cả danh sách. Nếu nền tảng cho chọn phạm vi quyền của khoá, chọn mức thấp nhất làm được việc, đặt ngày hết hạn, và thu hồi khi xong thử. Ghi lại khoá nào cấp cho việc gì để còn biết mà thu hồi (suy luận).

## Luật thư và dữ liệu khách

Đoạn này là **suy luận**, không phải tư vấn pháp lý. Gửi thư lạnh và nhắn tin tiếp thị chịu quy định khác nhau theo nước; nhiều nơi yêu cầu cách từ chối nhận, danh tính người gửi, hoặc sự đồng ý trước. Kỹ năng `sms` có nhắc chuyện được phép gửi trong mô tả [S1], nhưng bạn vẫn phải tự kiểm luật nơi người nhận ở. Với dữ liệu khách, chỉ đưa vào agent khi công ty cho phép và xoá thông tin không cần.

## Tài trợ và tính độc lập

README có mục đối tác trả phí, tệp `partners.json` ghi 8 đối tác đang hoạt động [S1] [S6]. Tài liệu quy tắc nói tiền mua sự hiện diện có công bố, không mua khuyến nghị; công cụ của tác giả bị buộc công bố chặt hơn đối tác [S9].

Đó là cam kết đáng ghi nhận, nhưng người viết không kiểm nó được giữ đến đâu. **Suy luận:** khi kỹ năng đề xuất một công cụ, hãy kiểm tra nó có trong danh sách đối tác trả phí không (kho đánh dấu ◆), và so với một lựa chọn khác.

## Cài đặt

README đưa nhiều cách: Skills CLI, GitHub CLI, plugin Claude Code, plugin Codex, clone chép tay, submodule, ZIP cho Claude web [S1]. Lệnh `/plugin` chỉ có trong phiên CLI tương tác [S1]. Người dùng bản 1.x lên 2.0 phải xoá thư mục tên cũ vì 17 kỹ năng đổi tên [S1]; lệnh xoá trong README là `rm -rf`, hãy đọc kỹ đang đứng ở đâu trước khi chạy (suy luận).

Để giữ ổn định, cài ở một phiên bản cụ thể và chỉ nâng khi đọc bảng phiên bản [S10].

## Đo kết quả cho đàng hoàng

Đoạn này là **suy luận**. Trước khi đổi gì, ghi lại con số hiện tại và chọn một số làm thước đo. Đổi từng thứ một, kẻo không biết cái nào tác dụng. Với trang ít người xem, khác biệt vài lượt có thể chỉ là ngẫu nhiên; đừng tuyên bố thắng sau vài ngày. Kho có kỹ năng thử A/B giúp hỏi đúng câu, gồm lúc nào được dừng [S1], nhưng người viết không kiểm cách tính của nó.

Ghi cả những lần thất bại. Sau vài tháng, sổ này là thứ quý hơn mọi mẹo chung, vì nó nói về khách của bạn.

## Kiểm một đề xuất trước khi làm

Đoạn này là **suy luận**. Khi agent đề xuất đổi trang giá hay gửi chiến dịch, hỏi bốn câu:

- Nó dựa trên dữ liệu nào của mình, hay trên mẹo chung?
- Nếu sai, mất gì và gỡ được không?
- Đo bằng số nào, trong bao lâu?
- Có lời hứa nào với khách mà mình không giữ được không?

Đề xuất không trả lời được thì là ý tưởng để thử nhỏ, chưa phải quyết định.

## Phản biện

- **Nhiều kỹ năng**, khó biết cái nào đáng tin bằng nhau; phải thử từng cái.
- **Mẹo tiếp thị cũ rất nhanh**; bảng phiên bản cho thấy cập nhật thường xuyên [S10].
- **Số liệu trong tệp** đến từ bên thứ ba, người viết không kiểm [S7].
- **Đối tác trả phí** có thể làm lệch lựa chọn công cụ, dù quy tắc nói không [S9].
- **Kịch bản gọi API thật** tăng rủi ro so với chỉ viết chữ [S5].

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử nếu bạn là đội nhỏ tự làm tiếp thị và muốn một khung để nghĩ. Không cần nếu đã có người chuyên, hay ngành bị quản lý chặt như y, tài chính mà mọi câu phải duyệt. Thử công bằng: chọn một trang, làm một thay đổi từ đề xuất, đo so với bản cũ trong thời gian đủ dài.

Một nhịp làm việc gợi ý cho người làm một mình (suy luận): đầu tuần đọc lại tệp bối cảnh và sửa chỗ đã cũ; giữa tuần chọn một việc, hỏi trợ lý, rồi tự quyết; cuối tuần ghi con số và điều khách vừa nói. Nhịp này quan trọng hơn chuyện cài bao nhiêu kỹ năng. Nếu sau một tháng tệp bối cảnh không được chạm tới, công cụ đang chạy trên thông tin cũ.

Khi có người khác tham gia, chia rõ ai được gửi và ai chỉ được soạn. Trợ lý soạn, một người đọc và chịu trách nhiệm, rồi mới đi. Ghi tên người duyệt vào sổ chiến dịch; khi khách phản hồi xấu, bạn biết hỏi ai và sửa quy trình ở đâu.

## Điều cần nhớ

- Viết tệp bối cảnh trước, và tự sửa nó.
- Cài từng kỹ năng, không cài hết.
- Khoá chỉ đọc; mọi lệnh gửi và chi tiền phải người duyệt.
- Số liệu trong tệp là giả thuyết để thử.

Đừng để trợ lý quyết định giọng thương hiệu thay bạn. Đọc to mọi thứ trước khi gửi, hỏi mình có nói vậy với khách đang đứng trước mặt không. Nếu không, sửa hoặc bỏ. Lời hứa quá tay làm mất khách lâu hơn là viết nhạt (suy luận).

## Lưu ý

Mọi mô tả hành vi của kỹ năng ở đây lấy từ tệp chỉ dẫn, không từ quan sát agent chạy thật. Agent có thể không làm đúng từng câu trong tệp, nhất là khi ngữ cảnh dài hay nhiều kỹ năng cùng khớp. Vì vậy việc người duyệt không bỏ được, dù tệp viết cẩn thận đến đâu. Nếu một lệnh trong bài không chạy, đọc hướng dẫn trong kho thay vì đoán thêm tuỳ chọn.

Bài đọc tệp ở commit `52e78c716af7` (21/12/2026), không cài, không chạy, không nối tài khoản. Không phải khuyến nghị mua hay dùng đối tác nào. Số sao và fork lấy ngày 24/12/2026 [S8]. Không phải tư vấn pháp lý về gửi thư hay dữ liệu cá nhân. Dự án đổi nhanh; đối chiếu tài liệu của bản bạn cài trước khi làm theo.

Người viết cũng không đăng ký, không thử và không kiểm các dịch vụ bên thứ ba được nhắc tới, giá của chúng hay chính sách dữ liệu của chúng.

## Nguồn tham khảo

- [S1] [coreyhaines31/marketingskills — README.md, 2026](https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/README.md)
- [S2] [coreyhaines31/marketingskills — LICENSE, 2026](https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/LICENSE)
- [S3] [coreyhaines31/marketingskills — skills/product-marketing/SKILL.md, 2026](https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/skills/product-marketing/SKILL.md)
- [S4] [coreyhaines31/marketingskills — tools/SETUP.md, 2026](https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/tools/SETUP.md)
- [S5] [coreyhaines31/marketingskills — tools/clis/README.md, 2026](https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/tools/clis/README.md)
- [S6] [coreyhaines31/marketingskills — partners.json, 2026](https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/partners.json)
- [S7] [coreyhaines31/marketingskills — skills/cold-email/SKILL.md, 2026](https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/skills/cold-email/SKILL.md)
- [S8] [coreyhaines31/marketingskills — GitHub API (68.237 sao, 10.226 fork, ngày 24/12/2026), 2026](https://github.com/coreyhaines31/marketingskills)
- [S9] [coreyhaines31/marketingskills — tools/PARTNERS.md, 2026](https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/tools/PARTNERS.md)
- [S10] [coreyhaines31/marketingskills — VERSIONS.md, 2026](https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/VERSIONS.md)
