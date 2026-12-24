---
id: R26
title: PPT Master: agent làm file PowerPoint sửa được
topic: ky-thuat
date: 2026-12-24
---
# PPT Master: agent làm file PowerPoint sửa được

## Dành cho người mới

Nhiều công cụ “làm slide bằng AI” trả về ảnh hoặc trang web, mở trong PowerPoint thì không sửa được từng chữ, từng hình. PPT Master đi hướng khác: bạn đưa tài liệu cho một agent, nó dựng ra file `.pptx` với hình khối, chữ, bảng và biểu đồ là đối tượng PowerPoint thật [S1].

- **Là gì:** một kỹ năng cho agent cộng nhiều kịch bản Python chạy trên máy bạn [S1] [S4].
- **Cần gì:** Python 3.10–3.14 và một công cụ agent đọc ghi file, chạy lệnh [S1].
- **Giấy phép:** MIT, © 2025–2026 Hugo He [S2]. Một phụ thuộc để đọc PDF dùng AGPL-3.0, xem phần giấy phép [S1].

Bài này lấy từ tệp trong kho ở commit đã ghim; chỗ ghi **suy luận** là của người viết. Người viết chưa cài, chưa chạy, chưa mở một deck do nó tạo.

**Thử lần đầu**

1. Tạo một môi trường ảo Python riêng, tải kho hoặc gói kỹ năng [S1].
2. `pip install -r requirements.txt` trong môi trường đó [S1].
3. Mở thư mục trong agent, đặt một tài liệu **không nhạy cảm** vào `projects/`.
4. Yêu cầu: “Làm deck 5 trang từ tài liệu này, cho tôi xem dàn ý trước.” [S1]

**Dấu hiệu thành công:** có file trong `exports/`, mở trong PowerPoint và bấm sửa được từng khối chữ.

## Tóm tắt

README mô tả nó là quy trình chạy trong công cụ agent: nói “làm deck từ PDF này”, chế độ Nhanh mặc định đọc nguồn, soạn trang, kiểm ảnh dựng thử và xuất `.pptx` trên máy; yêu cầu thì có chế độ Hướng dẫn để chốt yêu cầu và duyệt dàn ý trước [S1]. Bản đang đọc ghi phiên bản 8.1.0 trong tệp kỹ năng [S4].

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Kỹ năng tạo PPTX sửa được cho agent [S1] [S4] |
| Phiên bản | 8.1.0 [S4] |
| Giấy phép | MIT, © 2025–2026 Hugo He [S2] |
| Cần | Python 3.10–3.14 [S1] |
| Quy mô | 13.317 tệp được git theo dõi, khoảng 112 MB khi clone nông (người viết đo) |
| Phổ biến | 86.691 sao, 6.660 fork, đọc ngày 24/12/2026 [S8] |

Kho lớn vì có nhiều mẫu và ví dụ; README gợi ý gói chỉ chứa kỹ năng khoảng 23 MB ở trang Releases [S1].

## Một bộ slide tốt cần gì, trước cả công cụ

Đoạn này là kiến thức nền người viết giải thích. Công cụ dựng trang nhanh, nhưng không quyết định bạn muốn nói gì. Trước khi giao tài liệu, trả lời ba câu: ai xem, họ cần quyết hay làm gì sau buổi đó, và một câu bạn muốn họ nhớ. Ghi ba câu đó vào yêu cầu.

Không có chúng, máy thường tóm tắt tài liệu theo đúng thứ tự các chương, ra một bộ slide dài và đều đều. Có chúng, nó có cơ sở để bỏ bớt: ban giám đốc cần con số và lựa chọn, đội thực hiện cần các bước. Cùng một báo cáo nên cho hai bộ khác nhau.

Mỗi trang một ý, tiêu đề là câu kết luận chứ không phải chủ đề: “Chi phí giao hàng tăng do tuyến ngoại thành” nói được nhiều hơn “Chi phí giao hàng”. Đọc riêng các tiêu đề từ đầu đến cuối, nếu thành một câu chuyện thì bố cục ổn.

## Vì sao “sửa được” quan trọng

Đoạn này là **suy luận** cho người mới. Slide hiếm khi xong ở lần đầu. Sếp muốn đổi một số, đồng nghiệp muốn đổi thứ tự, tuần sau dữ liệu cập nhật. Nếu trang là ảnh, sửa một chữ cũng phải tạo lại cả trang và có thể ra bố cục khác. Nếu là đối tượng thật, bạn bấm vào và gõ.

README gọi đó là chiều sâu gốc: hình khối có núm chỉnh, biểu đồ và bảng gắn dữ liệu khi bật tuỳ chọn, công thức toán gốc, màu và phông theo chủ đề; nó cũng nói thẳng SmartArt được cố ý bỏ qua [S1].

Phần lớn người mới gặp lần đầu khái niệm “đối tượng gốc”. Nói đơn giản: PowerPoint biết đó là một hình chữ nhật, một đoạn chữ hay một biểu đồ, nên cho bạn đổi màu, kéo giãn, sửa số. Một ảnh chụp màn hình trông y hệt nhưng PowerPoint chỉ thấy các điểm màu. Cách kiểm nhanh là bấm vào một chữ: con trỏ nhập hiện ra thì là chữ thật.

## Hai chế độ làm việc

| Chế độ | Khi nào | Cách làm |
|---|---|---|
| Nhanh (mặc định) | Việc nội bộ, bản nháp | Đọc nguồn, tự chọn chi tiết, soạn và xuất một lượt [S1] |
| Hướng dẫn | Việc quan trọng | Chốt ràng buộc, đưa tài liệu tham chiếu, duyệt dàn ý trước khi soạn [S1] |

Lời khuyên (**suy luận**): bài trình bày cho khách hay lãnh đạo thì dùng chế độ Hướng dẫn. Sửa một dàn ý mất vài phút; sửa hai mươi trang đã dựng mất cả buổi.

Một ví dụ câu yêu cầu tốt: “Làm 8 trang cho trưởng phòng quyết có thuê thêm kho không. Trang đầu là khuyến nghị. Chỉ dùng số trong tệp đính kèm, chỗ nào thiếu thì ghi là thiếu.” Câu cuối quan trọng: nó cho trợ lý đường thoát hợp lệ thay vì điền số đẹp. Sau đó đọc dàn ý và xoá thẳng tay những trang không giúp người xem quyết định.

## Biểu đồ và bảng

Mặc định biểu đồ và bảng là hình sửa được. Muốn đối tượng biểu đồ của PowerPoint, có nút “Edit Data”, thì truyền `--native-charts-and-tables`, file có thêm hậu tố [S1]. Khác biệt đáng kể khi bạn cần cập nhật số hằng tháng.

Dù chọn cách nào, hãy đối chiếu từng con số trên biểu đồ với tài liệu nguồn. Máy có thể đọc nhầm đơn vị, nhầm cột hay làm tròn sai, và biểu đồ đẹp làm người xem tin hơn (suy luận).

Với bảng, câu hỏi là người xem cần tra hay cần so. Cần tra một giá trị thì bảng tốt; cần thấy xu hướng thì biểu đồ đường; so vài mục thì biểu đồ cột. Đừng để máy chọn biểu đồ tròn cho bảy mục gần bằng nhau, mắt không phân biệt nổi. Bảo nó đổi sang cột xếp từ lớn đến nhỏ.

## Cài kỹ năng

Có ba đường: `git clone` (khuyến nghị, cập nhật được), tải ZIP (không `git pull` được), hoặc qua `npx skills add` hay chợ plugin Claude Code [S1]. Hai đường sau chỉ lấy tệp kỹ năng, bạn vẫn phải cài phụ thuộc Python [S1].

Tệp kỹ năng yêu cầu chạy một bước kiểm tính toàn vẹn phần ghi công trước mọi việc: nếu tệp giấy phép, nhà tài trợ hay siêu dữ liệu bị sửa, kỹ năng dừng [S4] [S7]. Ai định tuỳ biến nên biết điều này.

Nếu máy bạn do công ty quản lý, việc cài Python và thư viện có thể cần quyền quản trị; hỏi bộ phận kỹ thuật trước. Môi trường ảo giữ các thư viện của dự án này tách khỏi phần còn lại, muốn bỏ chỉ việc xoá thư mục. Đừng chạy cài đặt bằng quyền quản trị chỉ để cho nhanh.

## Cập nhật

Với bản clone, `update_repo.py` kéo bản mới nhất và cài lại phụ thuộc khi danh sách đổi [S1]. README hiện khuyến khích mạnh việc nâng lên bản 8 [S1].

**Suy luận:** kéo bản mới nhất rồi chạy là tiện nhưng là chạy mã bạn chưa xem. Giữ một bản clone ghim ở commit đã dùng tốt; chỉ nâng khi có lý do, đọc ghi chú phát hành trước.

## Dữ liệu đi đâu

README nói: ngoài lời gọi mô hình AI và các dịch vụ tìm ảnh, tạo ảnh, giọng đọc bạn chủ động bật, toàn bộ quy trình chạy trên máy bạn [S1]. Nhưng “gọi mô hình AI” là phần lớn: nội dung tài liệu đi tới nhà cung cấp agent bạn chọn.

Danh sách phụ thuộc có `edge-tts`, `google-genai`, `requests` [S5]; theo hiểu biết chung của người viết, `edge-tts` gửi chữ tới dịch vụ đọc trực tuyến để tạo giọng, nên đừng dùng cho ghi chú mật.

README giới thiệu vài nhà tài trợ bán quyền truy cập mô hình theo kiểu trung gian [S1]. **Suy luận:** dùng trung gian nghĩa là tài liệu và khoá của bạn đi qua thêm một bên. Với dữ liệu công ty, chỉ dùng nhà cung cấp đã được duyệt.

Trước khi đưa tài liệu công ty vào, hỏi người phụ trách: công cụ agent nào được dùng, dữ liệu có được giữ lại hay dùng để huấn luyện không, và có loại tài liệu nào cấm. Nếu chưa có câu trả lời, thử trên tài liệu công khai trước. Xoá tên khách, số hợp đồng và thông tin cá nhân khỏi bản đưa vào khi chúng không cần cho bài trình bày.

## Ảnh và bản quyền

Kỹ năng có thể tạo ảnh bằng mô hình hoặc tìm ảnh web; README nói người thật, địa danh, tác phẩm, sản phẩm có tên thì lấy nguồn chính thức, không để AI bịa, và ghi công tự động khi giấy phép yêu cầu [S1]. Vẫn nên kiểm giấy phép từng ảnh trước khi công bố (suy luận).

Kho có một kịch bản **xoá dấu mờ** trên ảnh do Gemini tạo [S6]. Người viết **khuyên không dùng**: dấu đó giúp người xem biết ảnh do máy tạo, và xoá đi có thể trái điều khoản dịch vụ. Nếu cần ảnh không dấu, dùng nguồn được phép.

Khoá API thì để trong tệp `.env` đúng như README hướng dẫn, không dán vào khung trò chuyện, và thêm `.env` vào `.gitignore` nếu bạn đưa thư mục lên git [S1]. Khi nghi khoá đã lộ, thu hồi và tạo khoá mới ở trang của nhà cung cấp, đừng chỉ xoá tệp.

## Giấy phép cần chú ý

Mã của dự án là MIT [S2]. Bộ chuyển PDF tuỳ chọn dùng PyMuPDF theo AGPL-3.0; README dặn đọc kỹ trước khi phân phối lại một gói có kèm nó [S1]. Người dùng cá nhân làm deck thường không vướng, nhưng công ty đóng gói thành sản phẩm thì cần pháp lý xem (suy luận). Biểu tượng kèm theo có giấy phép và nhãn hiệu riêng, ghi trong tệp thông báo bên thứ ba [S1].

## Bảo mật

Chính sách xin báo lỗi riêng qua email, hứa xác nhận trong 72 giờ, hướng xử lý trong 7 ngày; chỉ bản mới nhất được vá [S3]. Phạm vi gồm các kịch bản Python; công cụ agent bên thứ ba nằm ngoài [S3].

Một rủi ro chung khi giao tài liệu cho agent: tài liệu tải từ ngoài có thể chứa câu ra lệnh. Agent có quyền chạy lệnh, nên đừng bỏ bước duyệt quyền khi nguồn không tin cậy (suy luận).

## Kiểm deck trước khi gửi

Đoạn này là **suy luận**, danh sách kiểm người viết đề xuất.

- Mở trong PowerPoint thật, không chỉ xem ảnh dựng thử.
- Chiếu toàn màn hình: chữ nhỏ nhất còn đọc được từ cuối phòng không?
- Dò mọi con số, tên, ngày với nguồn.
- Mở ghi chú người nói: có câu nào bịa không?
- Kiểm ảnh: được phép dùng và đúng người, đúng vật.
- Thử mở trên máy khác để phát hiện phông bị thay.

Nên nhờ một người chưa đọc tài liệu gốc xem deck một lượt rồi kể lại ý chính. Nếu họ kể khác điều bạn định nói, sửa tiêu đề và thứ tự trang trước, đừng sửa màu. Sau buổi trình bày, ghi lại câu hỏi nào người nghe hỏi mà slide lẽ ra phải trả lời; lần sau đưa câu đó vào yêu cầu ngay từ đầu. Đó là cách làm cho công cụ hữu ích dần, vì cái được cải thiện là đề bài của bạn.

## Phản biện

- **Cài đặt nhiều bước** hơn một dịch vụ web, người không quen Python sẽ vướng.
- **Chất lượng phụ thuộc mô hình**; README cũng thừa nhận mô hình mạnh đẩy trần cao hơn [S1].
- **Chi phí token** cho deck dài không nhỏ; người viết không đo.
- **Kho chứa nhiều nội dung quảng bá** của tác giả và nhà tài trợ [S1].
- **Chưa kiểm** tuyên bố về độ trung thực với định dạng PowerPoint.

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử khi bạn thường biến tài liệu thành slide và cần sửa tiếp bằng PowerPoint. Không đáng nếu chỉ cần ba trang một lần, hoặc công ty cấm đưa tài liệu cho mô hình ngoài. Muốn thử công bằng: lấy một tài liệu đã từng làm deck bằng tay, so thời gian tới bản gửi được, tính cả thời gian kiểm số.

Khi đã ưng quy trình, lưu lại một mẫu yêu cầu của riêng bạn: người xem, độ dài, giọng, những điều cấm. Dùng lại mẫu đó giúp các bộ slide nhất quán và bạn đỡ phải giải thích từ đầu. Xem lại mẫu mỗi vài tháng, vì công cụ và nhu cầu đều đổi.

## Điều cần nhớ

- Cái được lớn nhất là sửa được từng đối tượng.
- Duyệt dàn ý trước khi dựng khi việc quan trọng.
- Tài liệu đi tới nhà cung cấp mô hình; chọn cẩn thận.
- Đừng xoá dấu mờ; đừng tin số chưa đối chiếu.

## Lưu ý

Công cụ giúp dựng trang; trách nhiệm về nội dung, con số và quyền dùng ảnh vẫn thuộc người trình bày. Dự án đổi nhanh nên bài có thể cũ: hãy đối chiếu README của bản bạn dùng trước khi làm theo, nhất là phần cài đặt, cập nhật và tên các tuỳ chọn dòng lệnh. Nếu lệnh trong bài không chạy, đừng đoán thêm cờ; đọc tài liệu trong kho hoặc hỏi trên trang vấn đề của dự án. Người viết cũng không kiểm các liên kết tài trợ hay dịch vụ bên ngoài được nhắc đến.

Nếu chỉ định thử cho biết, dành nửa giờ trên một tài liệu công khai, ghi lại chỗ vướng khi cài và chỗ phải sửa tay trong deck. Hai ghi chú đó đủ để quyết có đi tiếp hay không, và giúp người sau trong nhóm khỏi vướng lại.

Bài đọc tệp ở commit `d9bcead83875` (24/12/2026), không cài, không chạy. Không phải khuyến nghị cài đặt. Giấy phép MIT, có phụ thuộc AGPL tuỳ chọn [S2] [S1]; số sao và fork lấy ngày 24/12/2026 [S8].

Mọi nhận định về chất lượng ở đây đến từ tài liệu của dự án, không từ phép đo của người viết.

## Nguồn tham khảo

- [S1] [hugohe3/ppt-master — README.md, 2026](https://github.com/hugohe3/ppt-master/blob/d9bcead838752b231c214eb954a8a62cfcc00876/README.md)
- [S2] [hugohe3/ppt-master — LICENSE, 2026](https://github.com/hugohe3/ppt-master/blob/d9bcead838752b231c214eb954a8a62cfcc00876/LICENSE)
- [S3] [hugohe3/ppt-master — SECURITY.md, 2026](https://github.com/hugohe3/ppt-master/blob/d9bcead838752b231c214eb954a8a62cfcc00876/SECURITY.md)
- [S4] [hugohe3/ppt-master — skills/ppt-master/SKILL.md, 2026](https://github.com/hugohe3/ppt-master/blob/d9bcead838752b231c214eb954a8a62cfcc00876/skills/ppt-master/SKILL.md)
- [S5] [hugohe3/ppt-master — skills/ppt-master/requirements.txt, 2026](https://github.com/hugohe3/ppt-master/blob/d9bcead838752b231c214eb954a8a62cfcc00876/skills/ppt-master/requirements.txt)
- [S6] [hugohe3/ppt-master — skills/ppt-master/scripts/gemini_watermark_remover.py, 2026](https://github.com/hugohe3/ppt-master/blob/d9bcead838752b231c214eb954a8a62cfcc00876/skills/ppt-master/scripts/gemini_watermark_remover.py)
- [S7] [hugohe3/ppt-master — skills/ppt-master/scripts/attribution_guard.py, 2026](https://github.com/hugohe3/ppt-master/blob/d9bcead838752b231c214eb954a8a62cfcc00876/skills/ppt-master/scripts/attribution_guard.py)
- [S8] [hugohe3/ppt-master — GitHub API (86.691 sao, 6.660 fork, ngày 24/12/2026), 2026](https://github.com/hugohe3/ppt-master)
