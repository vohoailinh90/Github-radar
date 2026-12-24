---
id: R25
title: Diagram Design: agent vẽ sơ đồ theo màu thương hiệu
topic: ky-thuat
date: 2026-12-24
---
# Diagram Design: agent vẽ sơ đồ theo màu thương hiệu

## Dành cho người mới

Bạn cần một sơ đồ cho bài viết hay slide. Vẽ tay thì lâu, còn bảo trợ lý vẽ thì thường ra mấy hộp bo tròn giống nhau. Diagram Design là một kỹ năng cho agent: bạn tả bằng lời, nó chọn loại sơ đồ, nêu kế hoạch, rồi viết ra **một tệp HTML có SVG** mở bằng cách bấm đúp [S1].

- **Là gì:** bộ chỉ dẫn, mẫu HTML và vài kịch bản Python chạy tại máy; không máy chủ, không tài khoản [S3].
- **Có gì:** tự mô tả 54 loại hình, từ kiến trúc, luồng, tuần tự đến biểu đồ [S1] [S5].
- **Giấy phép:** MIT, © 2025 Cathryn Lavery [S2].

Bài này lấy từ tệp trong kho ở commit đã ghim; chỗ ghi **suy luận** là của người viết. Người viết chưa cài, chưa chạy, chưa nhìn hình nó vẽ ra từ một đề bài của mình.

**Thử lần đầu**

1. Mở một dự án thử.
2. Cài: `npx skills add cathrynlavery/diagram-design` [S1].
3. Nói: “Vẽ sơ đồ kiến trúc: giao diện, máy chủ, cơ sở dữ liệu, bộ nhớ đệm.”
4. Khi được hỏi về kiểu dáng, chọn giữ mặc định để thử nhanh [S5].

**Dấu hiệu thành công:** trợ lý nói trước loại hình và những gì sẽ lược bỏ, rồi đưa một tệp `.html` mở được, không chữ đè nhau.

## Tóm tắt

Ý chính của dự án: mô hình đã hiểu nội dung, cái thiếu là gu, nên tác giả viết gu đó thành luật: một màu nhấn cho một hai thứ quan trọng, nét 1px, không đổ bóng, mọi toạ độ trên lưới 4px [S1]. Câu kim chỉ nam trong tệp kỹ năng là nước đi chất lượng nhất thường là xoá [S5].

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Kỹ năng vẽ sơ đồ HTML + SVG cho agent [S1] |
| Chủ dự án | LittleMight, công ty của Cathryn Lavery [S1] [S3] |
| Giấy phép | MIT, © 2025 Cathryn Lavery [S2] |
| Cần | Agent đọc được Agent Skills; xuất PNG cần Playwright [S1] |
| Quy mô | 857 tệp được git theo dõi (người viết đếm) |
| Phổ biến | 83.880 sao, 5.671 fork, đọc ngày 24/12/2026 [S7] |

## Khi nào nên vẽ

Trước khi vẽ, kỹ năng buộc tự hỏi: người đọc có học được nhiều hơn từ hình so với một đoạn văn viết tốt không [S5]? Nếu không thì đừng vẽ. Cụ thể [S1] [S5]:

- Danh sách các thứ: dùng bảng hoặc gạch đầu dòng.
- So sánh trước sau về thuộc tính: dùng bảng.
- Một hộp đơn có nhãn: cứ viết thành câu.
- Sơ đồ sống trong Git và đổi mỗi đợt làm việc: README khuyên Mermaid vì so được khác biệt và GitHub hiển thị sẵn.

Đây là lời khuyên đáng nhớ kể cả khi không dùng công cụ.

## Chọn đúng loại sơ đồ, nói cho người mới

Đoạn này là kiến thức nền người viết giải thích. Loại hình nên theo câu hỏi, không theo sở thích.

- **“Gồm những gì, nối với nhau ra sao?”** → sơ đồ kiến trúc: hộp là thành phần, đường là quan hệ.
- **“Việc đi theo thứ tự nào, rẽ ở đâu?”** → lưu đồ: bước và quyết định.
- **“Ai nói gì với ai, lúc nào?”** → sơ đồ tuần tự: cột là người tham gia, trục dọc là thời gian.
- **“Vật này đang ở trạng thái nào và chuyển sang đâu?”** → máy trạng thái: đơn mới, đã trả, đã giao, đã huỷ.
- **“Việc nào làm trước?”** → ma trận bốn ô theo tác động và công sức.

Nhầm loại là lỗi hay gặp: nhồi thời gian vào sơ đồ kiến trúc làm đường đi chằng chịt. Kỹ năng có cả một bảng chọn mẫu theo hành vi, ví dụ hàng chờ và nút thắt thì dùng sơ đồ luồng dữ liệu, so sánh hai đường kiểm luật thì dùng lưu đồ [S5]. Khi không chắc, hãy nói câu hỏi của bạn cho trợ lý thay vì tên loại hình.

## Luật giữ cho hình dễ đọc

Tệp kỹ năng đặt mật độ mục tiêu 4 trên 10: đủ đúng về kỹ thuật nhưng không cần người giải thích; quá 9 hộp thì có lẽ nên tách thành hai sơ đồ [S5]. Mỗi nút là một ý riêng, hai nút luôn đi cùng nhau thì gộp; mỗi đường nối phải mang thông tin, quan hệ đã rõ từ bố cục thì bỏ đường [S5].

Màu nhấn là công cụ biên tập: dùng cho một hai điểm cần nhìn trước, dùng cho năm thì mất tín hiệu [S5].

Ví dụ (**suy luận**): sơ đồ đặt món online có khách, trang web, máy chủ, cổng thanh toán, bếp. Câu chuyện muốn kể là “tiền đi đâu” thì tô nhấn cổng thanh toán, còn lại để trung tính. Muốn kể “đơn tới bếp thế nào” thì nhấn đường tới bếp. Một hình, một câu hỏi.

Thử tự áp các luật lên một hình cũ của bạn. Đếm số hộp. Gạch bỏ hộp nào xoá đi mà câu chuyện vẫn đúng. Xem còn bao nhiêu đường nối không cần nhãn vì ai cũng đoán được. Cuối cùng chỉ tô một chỗ. Thường hình sẽ nhỏ đi một nửa và dễ hiểu hơn, dù bạn không cài gì.

## Gắn màu thương hiệu

Đưa địa chỉ website, kỹ năng lấy trang chủ, rút bảng màu và phông, ánh xạ vào vai (nền, chữ, chữ phụ, nhấn), cho bạn xem khác biệt, rồi mới ghi [S1]. Nó kiểm tương phản chữ trên nền theo WCAG AA và đề xuất chỉnh nếu không đạt [S1]. README nói kỹ năng cần bạn xác nhận rõ trước khi liên hệ một địa chỉ ngoài [S1].

Lần đầu trong một dự án mà bảng màu còn mặc định, nó dừng lại hỏi; khi chạy không người canh, nó dùng mặc định và phải nói rõ điều đó [S5]. Nhiều khách hàng thì lưu thành hồ sơ tại `~/.diagram-design/profiles/` và đánh dấu trong từng dự án [S1].

Lưu ý (**suy luận**): lấy màu từ website của người khác không cho bạn quyền dùng thương hiệu của họ. Chỉ làm với thương hiệu của mình hoặc được phép.

Với người mới, phần này tiết kiệm công nhất: không phải chọn từng mã màu. Nhưng hãy nhìn bản đề xuất trước khi đồng ý. Website hay có màu chỉ dùng cho quảng cáo, hoặc chữ xám nhạt trên nền trắng khó đọc khi thu nhỏ trong slide. Nếu trợ lý đề nghị đổi một màu vì tương phản thấp, hãy chấp nhận cho sơ đồ, dù website vẫn giữ màu cũ.

## Một tệp HTML, rồi xuất ảnh

Kết quả là một tệp HTML tự chứa với SVG nội tuyến [S1]. Muốn đưa vào slide thì xuất SVG hoặc PNG; PNG cần cài Playwright và Chromium, mặc định tỷ lệ 2 lần [S1]. Mẫu nào cũng gắn tên và mô tả cho trình đọc màn hình [S1].

Điểm yếu README tự nêu: chất lượng phụ thuộc mô hình, cùng một lời có thể ra bố cục khác nhau, và kết quả không phải định dạng nguồn để sửa bằng kéo thả hay so khác biệt trong pull request [S1].

Một mẹo khi đưa vào slide (**suy luận**): xuất ảnh ở đúng tỷ lệ của khung sẽ chứa nó, rồi chiếu thử từ cuối phòng. Chữ nhỏ 9 đến 12px hợp cho trang web đọc gần, nhưng trên màn chiếu thường quá bé. Bảo trợ lý làm bản ít hộp hơn và chữ lớn hơn cho slide, thay vì thu nhỏ bản đầy đủ. Một slide chỉ nên chở một ý, giống luật một hình một câu hỏi.

## Nhập từ công cụ khác

Kỹ năng vẽ lại tệp draw.io, Mermaid, Excalidraw và PlantUML [S1] [S5]. Có bốn núm chỉnh đầu ra gồm định dạng, cỡ, mức chi tiết và người xem [S5]. Đây là vẽ lại chứ không phải chuyển đổi chính xác từng điểm, nên hãy đối chiếu đủ hộp và đường nối với bản gốc (suy luận).

## Kiểm bằng máy

Có `self_check.py` và `verify_geometry.py`: báo hộp chồng nhau, mũi tên xuyên hộp, nói rõ tên hộp và cần dời bao nhiêu px [S1] [S6]. Kho cung cấp một GitHub Action chạy các kiểm này trên sơ đồ đã commit; README khuyên thay `@main` bằng mã commit đầy đủ nếu muốn chỉ nhận cập nhật sau khi đã xem [S1].

Máy kiểm được hình học, không kiểm được sơ đồ có đúng sự thật không. Người hiểu hệ thống vẫn phải đọc từng mũi tên.

## Quyền truy cập và riêng tư

Chính sách riêng tư (hiệu lực 21/12/2026) nói kỹ năng không có máy chủ, không tài khoản, không phân tích hay đo lường [S3]. Nội dung bạn đưa vẫn đi qua nhà cung cấp agent theo chính sách của họ [S3].

Yêu cầu mạng đáng chú ý:

- Sơ đồ nạp phông từ Google Fonts khi mở, nên Google thấy IP người xem. Chọn phông hệ thống thì tệp không gọi mạng nào [S1] [S3].
- Gắn thương hiệu từ website thì agent tải vài trang của site đó [S3].
- Công cụ báo lỗi có thể tìm trùng bằng `gh` (gửi từ khoá lên GitHub) hoặc đăng công khai khi bạn chọn gửi; hãy đọc bản nháp trước [S3].

## Máy chủ MCP

Kho kèm một máy chủ MCP nhỏ chạy tại máy qua stdio, chỉ cần Python 3.9 trở lên, có ba việc: kiểm, dựng ảnh xem trước, xuất [S1]. Nó chỉ làm trên tệp đã có, không tự vẽ, và không ghi gì khi kiểm còn báo lỗi [S1]. Cài kỹ năng không tự bật máy chủ này [S1].

Người mới không cần nó; kỹ năng là đủ để bắt đầu.

## Cài đặt và cập nhật

Có `npx skills add`, chợ plugin của Claude Code và Codex, hoặc ZIP cho Claude Desktop (giới hạn 200 tệp nên phải dựng bản gọn) [S1]. README nói bản chính thức chỉ đến từ kho này [S1].

README hướng dẫn bật tự cập nhật trong Claude Code [S1]. **Suy luận:** tiện, nhưng là để mã mới của người khác tự vào máy. Dự án không phát hành phiên bản đánh số như một kênh hỗ trợ riêng; bản vá bảo mật vào commit mới nhất của `main` [S4]. Ai cần ổn định thì ghim một commit đã xem và cập nhật có chủ đích.

## Một lần làm việc mẫu

Đoạn này là **suy luận**, một kịch bản người viết dựng để minh hoạ, không phải bản ghi một lần chạy.

Bạn viết: “Vẽ luồng quên mật khẩu cho người không rành kỹ thuật.” Câu tốt nên nói thêm ai xem và họ cần quyết gì: “Để chủ cửa hàng hiểu vì sao thư có thể đến muộn.” Trợ lý đề xuất một lưu đồ sáu bước và nói sẽ bỏ chi tiết mã hoá. Bạn đồng ý, hoặc bảo giữ lại bước hết hạn đường dẫn vì khách hay hỏi.

Khi tệp ra, mở bằng trình duyệt, thu cửa sổ còn một nửa và đọc lại. Sau đó kể cho một người khác trong mười giây họ nhìn. Nếu họ nói sai thứ tự, sửa hình chứ đừng viết thêm chú thích. Chú thích dài là dấu hiệu hình chưa rõ.

Cuối cùng lưu tệp HTML cùng dự án, ghi ngày và phiên bản hệ thống mà nó mô tả. Vài tháng sau, người đọc cần biết hình còn đúng hay đã cũ. Nếu luồng đổi, xoá hoặc vẽ lại; sơ đồ cũ để nguyên sẽ dạy sai người mới vào nhóm.

## Đọc sơ đồ do máy vẽ

Đoạn này là **suy luận**. Trước khi dùng, hãy kiểm bốn điều. Một, mỗi hộp có tồn tại thật trong hệ thống không; trợ lý đôi khi thêm “bộ cân bằng tải” vì sơ đồ kiểu đó thường có. Hai, chiều mũi tên: ai gọi ai, dữ liệu đi hướng nào. Ba, nhãn đường nối có nói đúng giao thức hay hành động không. Bốn, người ngoài nhóm nhìn mười giây có kể lại được ý chính không.

Một sơ đồ đẹp mà sai nguy hiểm hơn một sơ đồ xấu mà đúng, vì người ta tin hình đẹp.

Một cách tập: chọn một phần nhỏ của hệ thống mà bạn biết rõ, ví dụ đăng nhập, rồi so hình máy vẽ với trí nhớ của bạn và với mã. Chỗ lệch là bài học cho cả hai phía, hoặc máy đoán sai, hoặc hiểu biết của bạn đã cũ.

Người mới cũng nên nhớ rằng sơ đồ là công cụ để suy nghĩ, không chỉ để trình bày. Khi không vẽ nổi một mũi tên vì không biết dữ liệu đi đâu, đó là phát hiện đáng giá: hãy đi hỏi hoặc đọc mã trước khi để máy điền vào chỗ trống. Một hộp ghi “chưa rõ” trung thực hơn một đường nối đoán. Ghi chỗ chưa rõ ra cũng giúp đồng nghiệp biết phải trả lời câu gì.

## Phản biện

- **Một gu duy nhất.** Phong cách kiểu tạp chí không hợp mọi tài liệu kỹ thuật.
- **Không tái lập chính xác:** vẽ lại có thể khác, khó duy trì sơ đồ sống.
- **Tệp kỹ năng dài**, khoảng 3.300 chữ (người viết đếm), cộng nhiều tài liệu tham chiếu, tốn ngữ cảnh.
- **Chưa đo** được rằng người đọc hiểu nhanh hơn với phong cách này.

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử cho hình sẽ công bố: bài blog, slide, tài liệu giới thiệu. Không hợp cho sơ đồ kiến trúc đổi hằng tuần trong kho mã. Với người học hệ thống, nhờ nó vẽ rồi tự sửa chỗ sai cũng là cách học tốt, miễn là bạn đối chiếu với mã thật.

Trước khi quyết định, thử một việc nhỏ có thể đo: vẽ lại một sơ đồ bạn đã từng vẽ tay, ghi thời gian, đếm số chỗ phải sửa, rồi đưa cả hai cho một đồng nghiệp chọn hình dễ hiểu hơn mà không nói hình nào do máy làm.

## Điều cần nhớ

- Hỏi trước: có cần hình không.
- Một hình trả lời một câu hỏi, một hai điểm nhấn.
- Phông Google nghĩa là có gọi mạng; chọn phông hệ thống nếu cần kín.
- Người hiểu hệ thống phải duyệt mũi tên.

## Lưu ý

Bài đọc tệp ở commit `aadb0331b392` (22/12/2026), không cài, không chạy. Không phải khuyến nghị cài đặt. Giấy phép MIT [S2]; số sao và fork lấy ngày 24/12/2026 [S7].

## Nguồn tham khảo

- [S1] [cathrynlavery/diagram-design — README.md, 2026](https://github.com/cathrynlavery/diagram-design/blob/aadb0331b392a43329d6bae45f5976e22a519a24/README.md)
- [S2] [cathrynlavery/diagram-design — LICENSE, 2026](https://github.com/cathrynlavery/diagram-design/blob/aadb0331b392a43329d6bae45f5976e22a519a24/LICENSE)
- [S3] [cathrynlavery/diagram-design — PRIVACY.md, 2026](https://github.com/cathrynlavery/diagram-design/blob/aadb0331b392a43329d6bae45f5976e22a519a24/PRIVACY.md)
- [S4] [cathrynlavery/diagram-design — SECURITY.md, 2026](https://github.com/cathrynlavery/diagram-design/blob/aadb0331b392a43329d6bae45f5976e22a519a24/SECURITY.md)
- [S5] [cathrynlavery/diagram-design — skills/diagram-design/SKILL.md, 2026](https://github.com/cathrynlavery/diagram-design/blob/aadb0331b392a43329d6bae45f5976e22a519a24/skills/diagram-design/SKILL.md)
- [S6] [cathrynlavery/diagram-design — CHANGELOG.md, 2026](https://github.com/cathrynlavery/diagram-design/blob/aadb0331b392a43329d6bae45f5976e22a519a24/CHANGELOG.md)
- [S7] [cathrynlavery/diagram-design — GitHub API (83.880 sao, 5.671 fork, ngày 24/12/2026), 2026](https://github.com/cathrynlavery/diagram-design)
