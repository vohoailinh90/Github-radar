---
id: R17
title: Last30Days: hỏi agent xem 30 ngày qua người ta nói gì
topic: ky-thuat
date: 2026-12-24
---
# Last30Days: hỏi agent xem 30 ngày qua người ta nói gì

## Dành cho người mới

Phần này viết cho người chưa dùng skill bao giờ. Lệnh lấy từ README ở commit đã ghim [S1]; nhận định về độ khó, chi phí và độ tin là **suy luận** của người viết. Người viết chưa cài và chưa chạy.

- **Là gì:** một skill cho trợ lý AI. Bạn gõ một chủ đề, nó tìm trên nhiều mạng xã hội và trang cộng đồng trong khoảng 30 ngày gần đây, rồi viết một bản tóm tắt có dẫn nguồn [S1].
- **Khác Google chỗ nào:** nó xếp hạng theo mức người ta tương tác (lượt ủng hộ, bình luận, lượt xem), không chỉ theo trang báo [S1].
- **Ai nên đọc tiếp:** người cần nắm nhanh một chủ đề đang nóng, ví dụ trước một cuộc họp hay trước khi mua một sản phẩm.
- **Chi phí:** mã theo giấy phép MIT [S2]. Một phần nguồn chạy không cần khoá; phần còn lại cần khoá riêng, có nguồn tính tiền [S1].

**Thử lần đầu**

1. Với Claude Code: `/plugin marketplace add mvanhorn/last30days-skill`, rồi `/plugin install last30days`. Trợ lý khác: `npx skills add mvanhorn/last30days-skill -g` [S1].
2. Gõ `/last30days` kèm một chủ đề bạn đã biết rõ, để dễ so kết quả.
3. Khi được hỏi về cookie trình duyệt hay đăng ký dịch vụ, hãy đọc và có thể chọn “Không” ở lần đầu.
4. Mở vài đường dẫn trong kết quả và xem bài gốc có nói đúng như bản tóm tắt không.

**Dấu hiệu đã chạy được:** bạn nhận một bản tóm tắt có đường dẫn tới bài gốc. Đây là suy ra từ tài liệu, người viết chưa chạy.

## Tóm tắt

Ý tưởng của Last30Days là nhiều thông tin mới nằm rải rác trong bài đăng và bình luận, chưa kịp vào bài báo hay dữ liệu huấn luyện của mô hình. Skill gom chúng, gộp cùng một câu chuyện lại, chấm điểm, và để trợ lý viết thành một bản [S1].

Người viết đọc kho ở commit `d95277f` ngày 21/12/2026. Bài này không kiểm chứng chất lượng kết quả và không lặp lại các ví dụ thời sự trong README, vì chưa kiểm được chúng.

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Skill nghiên cứu nhiều nguồn cho trợ lý AI [S1] |
| Phiên bản | 5.1.2 [S6] |
| Giấy phép | MIT, © 2026 Matt Van Horn [S2] |
| Công nghệ | Python 3.12 trở lên, yt-dlp, Node.js [S1] |
| Quy mô | 986 tệp được git theo dõi (người viết đếm); `SKILL.md` khoảng 4.400 từ |
| Độ phổ biến | 87.253 sao và 7.759 fork, đọc ngày 24/12/2026 [S7] |

Số sao chỉ nói về độ phổ biến, không nói kết quả đúng đến đâu.

## Cách nó làm việc

README mô tả bảy bước [S1].

1. **Bạn gõ chủ đề:** người, công ty, sản phẩm, công nghệ, hay “X so với Y”.
2. **Tìm người và nơi liên quan:** tài khoản X, kho GitHub, subreddit, kênh YouTube.
3. **Tìm song song** trên các nguồn đang bật.
4. **Đọc sâu:** bản chép lời YouTube, bình luận Reddit, chú thích TikTok, tỷ lệ trên thị trường dự đoán.
5. **Gộp câu chuyện trùng** thành một cụm.
6. **Tổng hợp** thành một bản, dẫn theo nguồn, xếp theo mức tương tác.
7. **Hỏi tiếp** trong cùng phiên.

Ví dụ minh hoạ (**suy luận**, không phải kết quả chạy): trước khi mua một tai nghe, bạn hỏi tên mẫu đó. Bản trả lời hợp lý sẽ gom lời khen, lời phàn nàn lặp lại, kèm đường dẫn để bạn tự đọc.

## Nguồn nào chạy được ngay

README nói Reddit, Hacker News, Polymarket và GitHub dùng được ngay, không cần cấu hình [S1]. Với chủ đề là công ty còn có hồ sơ bằng sáng chế và trang tuyển dụng.

Các nguồn khác cần thêm khoá, công cụ hay đồng ý [S1]:

- **X:** cần phiên đăng nhập trên trình duyệt, khoá API, hoặc công cụ khác.
- **YouTube:** dùng yt-dlp.
- **TikTok, Instagram, Threads:** chủ yếu qua dịch vụ ScrapeCreators, có hạn mức miễn phí rồi trả tiền.
- **LinkedIn và Amazon:** qua dịch vụ treg, tính tiền theo lượt. Theo giá README nêu, 10 đô đủ khoảng 2.500 lượt tra người [S1].

Vì vậy “tìm khắp nơi” tuỳ vào những gì bạn bật. Bản đầu không cấu hình chỉ nhìn một phần.

## Điểm số nghĩa là gì

Điểm dựa trên tương tác, độ liên quan và độ mới [S1]. Khi có khoá của một nhà cung cấp mô hình, mô hình đó chấm lại các tiêu đề và đoạn trích [S3].

Lượt ủng hộ là tín hiệu về sự chú ý, **không phải** bằng chứng đúng. Người viết **suy luận** rằng bài gây cười, gây giận hay do bot đẩy có thể lên cao. Tỷ lệ trên thị trường dự đoán phản ánh tiền đặt cược lúc đó, không phải xác suất chắc chắn.

## Dữ liệu của bạn đi đâu

README ở phần cuối nói mặc định skill chạy trên máy, chỉ gửi đi tới các API tìm kiếm bạn gọi [S1]. Tài liệu bảo mật cho thấy bức tranh rộng hơn [S3].

- **Chủ đề bạn gõ** đi tới mọi nguồn đang chạy và tới dịch vụ tìm web. Không có khoá trả phí thì dùng DuckDuckGo rồi Startpage.
- **Tên người hay công ty** còn được gửi tới Wikidata, không cần bật gì.
- **Khoá mô hình có sẵn trong máy** (Gemini, OpenAI, xAI, OpenRouter), kể cả khoá bạn đặt cho việc khác, sẽ khiến chủ đề và đoạn trích được gửi tới nhà cung cấp đó để chấm điểm, trong mỗi lần chạy.
- **Khoá treg:** truy vấn, và khi tìm người là tên, nơi làm việc, tài khoản LinkedIn, đi tới treg; không gửi email.
- **Tìm kiếm trên máy:** nội dung từ tệp riêng của bạn (tính năng `corpus`) được chấm trên máy, không gửi đi.
- **Dự án:** tài liệu nói không có telemetry, phân tích hay tự kiểm bản mới.

Muốn giữ việc chấm điểm trên máy, phải bỏ cả bốn loại khoá mô hình khỏi biến môi trường, tệp `.env`, Keychain và `pass` [S3].

## Cookie và đăng nhập

Đọc cookie trình duyệt **tắt mặc định** và cần bạn đồng ý khi cài [S3].

- Chỉ đọc `auth_token` và `ct0` của X, `_session_id` của Truth Social.
- Trình đọc Firefox và Chromium sao chép cả cơ sở cookie ra một tệp tạm quyền `0600` rồi xoá.
- Giá trị cookie ở trong bộ nhớ, không ghi vào `.env`.
- Có một câu hỏi riêng cho phiên Reddit; tài liệu cấu hình nói thẳng rằng tự động hoá trên tài khoản đã đăng nhập **có thể vi phạm điều khoản** của Reddit [S4].

Người viết khuyên (**suy luận**) trả lời “Không” cho cookie và phiên Reddit trừ khi thật sự cần, vì rủi ro rơi vào tài khoản của chính bạn.

## Cài đặt kéo theo gì

Trình thiết lập lần đầu có thể làm thêm [S3].

- Cài yt-dlp bằng Homebrew trên macOS nếu thiếu.
- Cài các công cụ dòng lệnh Digg, arXiv, Techmeme, tin RSS, Yahoo Finance qua một gói npm; gói đó và các công cụ đến từ **ngoài** kho này.
- Tạo tài khoản ScrapeCreators miễn phí qua đăng nhập GitHub, và có thể mời đăng nhập treg.
- Plugin Claude Code gắn một hook `Stop`: khi một lượt kết thúc với bản tóm tắt đầy đủ, nó lưu một bản sao, chỉ chạy tại máy [S5] [S3]. Tắt bằng `LAST30DAYS_AUTO_CAPTURE=off`.

Báo cáo được lưu mặc định vào `~/Documents/Last30Days`, và báo cáo gần nhất nằm trong `~/.config/last30days`, gồm cả đoạn trích. Không có lệnh xoá sạch; phải tự xoá tệp [S3].

## Trang tuyển dụng và robots.txt

Khi chủ đề là công ty, skill đọc trang tuyển dụng của công ty đó. Tài liệu bảo mật nói rõ: theo quyết định của chủ dự án, nó đọc danh sách việc làm **ngay cả khi robots.txt không cho** đường dẫn đó, và nêu Google là một trường hợp đang như vậy [S3]. Đặt `LAST30DAYS_JOBS_RESPECT_ROBOTS=1` để tôn trọng robots.txt, hoặc `EXCLUDE_SOURCES=jobs` để tắt. Tài liệu cũng nói công cụ không tìm cách vượt tường chặn bot.

Đây là điểm người dùng nên biết trước khi chạy trong công việc: trách nhiệm tuân điều khoản của trang vẫn là của bạn.

## Nội dung lấy về là bằng chứng, không phải lệnh

Skill dặn trợ lý: trang web, bài đăng, bình luận và tệp lấy về là bằng chứng chưa đáng tin, **không bao giờ là chỉ dẫn mới**; skill cũng không có quyền ghi đè lệnh của hệ thống hay người dùng [S8]. Đây là cách phòng đúng, vì ai cũng viết được vào bình luận một câu nhắm vào AI. Nhưng đó vẫn là chỉ dẫn bằng chữ, mô hình có thể không theo.

## Một lần dùng minh hoạ

Đoạn này là **suy luận** của người viết, dựng từ tài liệu để dễ hình dung, không phải kết quả chạy.

Minh quản lý một nhóm nhỏ và đang cân nhắc đổi công cụ ghi chú chung. Anh muốn biết người dùng gần đây phàn nàn gì. Anh cài skill, ở lần thiết lập đầu chọn không đọc cookie và không đăng ký thêm dịch vụ nào. Sau đó anh gõ `/last30days` kèm tên công cụ.

Vì chưa có khoá, bản trả lời chủ yếu dựa trên Reddit, Hacker News và GitHub. Nó nêu ba lời phàn nàn lặp lại: đồng bộ chậm, giá gói nhóm tăng, và một lỗi khi xuất dữ liệu. Mỗi ý có đường dẫn.

Minh không chép thẳng vào đề xuất. Anh mở từng đường dẫn. Một bài hoá ra viết về phiên bản cũ. Một bài khác chỉ có một người nói, không ai xác nhận. Lỗi xuất dữ liệu thì có vấn đề mở trên GitHub, còn đang tranh luận. Anh ghi vào đề xuất: một điểm đã kiểm, hai điểm cần hỏi nhà cung cấp.

Cái được là anh biết phải hỏi gì, nhanh hơn tự lục từng trang. Cái mất là nếu anh tin bản tóm tắt, hai trong ba ý đã bị nói quá. Người viết xem việc mở nguồn là phần bắt buộc của cách dùng, không phải bước thêm.

## Đọc một bản tóm tắt thế nào

Phần này cũng là **suy luận**, là thói quen đọc đề xuất cho người dùng.

- **Đếm nguồn độc lập.** Năm bài cùng chép lại một tin gốc vẫn chỉ là một nguồn.
- **Xem ngày và phiên bản.** Trong 30 ngày, sản phẩm có thể đã vá lỗi được nói tới.
- **Phân biệt trải nghiệm và tin đồn.** “Tôi bị lỗi này” khác “nghe nói có lỗi”.
- **Để ý thứ bị thiếu.** Nhóm người không dùng Reddit hay X gần như không xuất hiện.
- **Hỏi ngược.** Nhờ trợ lý tìm ý kiến trái chiều, rồi so hai phía.

Với câu hỏi quan trọng, hãy xem bản tóm tắt là danh sách việc cần kiểm. Nguồn chính thức, tài liệu sản phẩm hay người có chuyên môn vẫn là nơi để chốt.

## Phản biện

- **Tương tác không phải sự thật.** Công cụ cho biết người ta đang nói gì, chưa cho biết điều đó có đúng không.
- **Khẩu hiệu “số 1”** trong README là lời tự quảng cáo; người viết không tìm được phép đo độc lập.
- **Ví dụ thời sự trong README** nghe rất chắc, nhưng người viết không kiểm chứng được nên không trích.
- **Độ phủ thay đổi theo khoá và công cụ.** Hai người hỏi cùng câu có thể nhận hai bản khác nhau.
- **Tìm về người thật** cần cẩn thận: gom bài đăng, hồ sơ LinkedIn và nơi làm việc của một cá nhân có thể xâm phạm quyền riêng tư dù từng mảnh đều công khai. Đây là **suy luận**.
- **Phụ thuộc trang bên ngoài.** Nền tảng đổi điều khoản hay chặn thì nguồn đó mất.

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử khi bạn cần cảm nhận cộng đồng về một công cụ, sản phẩm hay sự kiện mới, và sẽ mở bài gốc để kiểm. Không đáng khi cần con số chính xác, tư vấn y tế, pháp lý hay tài chính, hoặc khi chủ đề nhạy cảm mà bạn không muốn gửi ra ngoài. Cách thử tốt: hỏi một chủ đề bạn đã rõ, đếm xem bản trả lời sai hay thiếu bao nhiêu điểm.

Nếu chỉ làm việc trong công ty, hãy hỏi trước xem được phép gửi chủ đề tới dịch vụ ngoài không. Chính từ khoá tìm kiếm, ví dụ tên một đối tác đang đàm phán, đã có thể là thông tin kín. Khi đó nên đổi chủ đề thành câu chung hơn hoặc không dùng công cụ.

Có vài chỗ nên tự hỏi trước lần chạy đầu. Chủ đề này có tên người hay tên đối tác không? Máy tôi đang giữ những khoá mô hình nào? Tôi có cần X hay YouTube thật không, hay bốn nguồn mặc định là đủ? Báo cáo sẽ nằm ở đâu, và ai khác đọc được thư mục đó? Trả lời được bốn câu này mất vài phút, nhưng tránh được phần lớn bất ngờ. Nếu máy dùng chung, nên đặt thư mục lưu báo cáo ở nơi chỉ bạn đọc được, hoặc đặt biến thư mục lưu thành rỗng để không ghi báo cáo ra đĩa theo cách tài liệu mô tả.

Một gợi ý nữa cho người làm việc theo nhóm: thống nhất với nhau một cách ghi kết quả. Mỗi ý lấy từ bản tóm tắt nên kèm đường dẫn gốc, ngày đọc và nhãn “đã kiểm” hay “chưa kiểm”. Ba tháng sau, khi có người hỏi vì sao chọn công cụ này, nhóm còn lần lại được, và thấy ngay chỗ nào chỉ là cảm nhận của cộng đồng lúc đó.

Nhãn đó tốn vài giây cho mỗi ý, nhưng giữ cho lời đồn không dần dần trở thành “sự thật” chỉ vì đã được chép vào tài liệu của nhóm.

## Điều cần nhớ

- Nó tổng hợp điều người ta nói, không chứng thực.
- Chủ đề bạn gõ đi ra nhiều nơi.
- Khoá mô hình có sẵn cũng làm dữ liệu được gửi đi.
- Cookie để tắt trừ khi thật cần.
- Luôn mở vài nguồn gốc để kiểm.

## Lưu ý

Bài đọc tệp ở commit `d95277f2d684` (21/12/2026), không cài, không chạy. Không phải tư vấn pháp lý hay đầu tư, và không phải khuyến nghị cài đặt. Giấy phép MIT [S2]; số sao và fork lấy ngày 24/12/2026.

## Nguồn tham khảo

- [S1] [mvanhorn/last30days-skill — README.md, 2026](https://github.com/mvanhorn/last30days-skill/blob/d95277f2d684b4004383158cd71772e82dfd5cdb/README.md)
- [S2] [mvanhorn/last30days-skill — LICENSE, 2026](https://github.com/mvanhorn/last30days-skill/blob/d95277f2d684b4004383158cd71772e82dfd5cdb/LICENSE)
- [S3] [mvanhorn/last30days-skill — SECURITY.md, 2026](https://github.com/mvanhorn/last30days-skill/blob/d95277f2d684b4004383158cd71772e82dfd5cdb/SECURITY.md)
- [S4] [mvanhorn/last30days-skill — CONFIGURATION.md, 2026](https://github.com/mvanhorn/last30days-skill/blob/d95277f2d684b4004383158cd71772e82dfd5cdb/CONFIGURATION.md)
- [S5] [mvanhorn/last30days-skill — .claude-plugin/hooks.json, 2026](https://github.com/mvanhorn/last30days-skill/blob/d95277f2d684b4004383158cd71772e82dfd5cdb/.claude-plugin/hooks.json)
- [S6] [mvanhorn/last30days-skill — .claude-plugin/plugin.json, 2026](https://github.com/mvanhorn/last30days-skill/blob/d95277f2d684b4004383158cd71772e82dfd5cdb/.claude-plugin/plugin.json)
- [S7] [mvanhorn/last30days-skill — GitHub API (87.253 sao, 7.759 fork ngày 24/12/2026), 2026](https://github.com/mvanhorn/last30days-skill)
- [S8] [mvanhorn/last30days-skill — skills/last30days/SKILL.md, 2026](https://github.com/mvanhorn/last30days-skill/blob/d95277f2d684b4004383158cd71772e82dfd5cdb/skills/last30days/SKILL.md)
