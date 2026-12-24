---
id: R30
title: HyperFrames: làm video từ HTML cùng trợ lý AI
topic: ky-thuat
date: 2026-12-24
---
# HyperFrames: làm video từ HTML cùng trợ lý AI

## Dành cho người mới

**Vài từ dùng trong bài:** agent là trợ lý AI có thể tự làm một số việc trên máy bạn, như đọc tệp hay chạy lệnh. Kỹ năng (skill) là một tệp chỉ dẫn để trợ lý đọc và làm theo.

Làm một đoạn video ngắn thường đòi phần mềm dựng phim và nhiều giờ kéo thả. HyperFrames đi đường khác: video được viết như một trang web, rồi máy chụp từng khung của trang đó và ghép thành tệp phim [S1]. Vì trang web là chữ, trợ lý AI đọc và sửa được. Bạn nói “cho tiêu đề to hơn”, nó sửa đúng dòng đó rồi dựng lại.

- **Là gì:** khung làm video mã nguồn mở của công ty HeyGen, kèm bộ kỹ năng cho agent và một trình biên tập tên HyperFrames Studio [S1].
- **Cho ai:** người muốn làm video giới thiệu, giải thích, phụ đề, biểu đồ động mà chịu được việc gõ vài lệnh, hoặc dùng Studio không cần mã [S1] [S4].
- **Giấy phép:** Apache 2.0, được dùng và sửa, kể cả cho việc kinh doanh, theo điều khoản của giấy phép [S2] [S3].

Bài đọc tài liệu trong kho ở một bản đã ghim; chỗ ghi **suy luận** là của người viết. Người viết chưa cài, chưa dựng video nào và chưa đăng ký dịch vụ.

**Thử lần đầu**

Nếu không muốn gõ lệnh, hãy dùng Studio trên trình duyệt (xem cuối mục này). Nếu muốn gõ lệnh: **cửa sổ lệnh** là nơi bạn gõ yêu cầu bằng chữ cho máy. Trước hết cần hai phần mềm miễn phí: Node.js bản 22.19 trở lên (để chạy công cụ) và FFmpeg (để ghép ảnh, tiếng thành video) [S1].

1. Mở cửa sổ lệnh, chạy `npx hyperframes init my-video` [S1].
2. Chuyển vào thư mục vừa tạo bằng `cd my-video`.
3. Chạy `npx hyperframes preview` để xem thử ngay trong trình duyệt [S1].
4. Chạy `npx hyperframes render` để ra tệp MP4 [S1].

**Dấu hiệu thành công:** trong thư mục dự án có một tệp video mở được và giống bản xem trước.

Nếu chữ “cửa sổ lệnh” làm bạn ngại, có đường khác: Studio chạy trong trình duyệt, đăng nhập bằng tài khoản HeyGen miễn phí, mô tả video bằng lời [S1] [S4]. Đường đó dễ hơn nhưng việc của bạn đi qua máy chủ của hãng.

## Tóm tắt

Theo trang giới thiệu của dự án (tệp README), bạn có thể tạo video mới, sửa cảnh đã quay, hoặc làm phỏng theo một video bạn thích thành dự án sửa được [S1]. Phần lõi là khung mã nguồn mở biến HTML, CSS, JavaScript và các tệp ảnh, tiếng thành video MP4, và dựng lại cùng một dự án thì ra hình giống nhau [S1].

Điểm đáng chú ý cho người thường là bạn giữ được một dự án, không chỉ một tệp video. Muốn đổi chữ, đổi nhịp, thêm phụ đề, bạn yêu cầu và chỉ phần đó đổi [S1]. Điểm cần để ý là một phần tiện ích nằm sau tài khoản và gói trả phí [S3], công cụ có gửi dữ liệu sử dụng về hãng [S7], và việc giả giọng, giả mặt hay dựng lại video của người khác cần bạn tự cân nhắc [S8].

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Khung biến trang web thành video, có kỹ năng cho agent [S1] |
| Của ai | HeyGen [S1] |
| Giấy phép | Apache 2.0 [S2] |
| Cần gì | Node.js 22.19 trở lên và FFmpeg [S1] |
| Kỹ năng | 10 kỹ năng được công bố [S1] |
| Phổ biến | 113.253 sao, 10.683 fork, đọc ngày 24/12/2026 [S9] |

Số sao cho thấy nhiều người quan tâm, không cho biết video làm ra có hay hay không. Đừng đọc nó như một chứng nhận chất lượng.

## Vài từ cần biết trước

Đây là giải thích của người viết. **HTML** là ngôn ngữ dùng để viết trang web; **CSS** quyết định màu, cỡ chữ, vị trí; **JavaScript** làm cho thứ gì đó chuyển động. **Khung hình** là một ảnh đứng yên; video ba mươi khung mỗi giây là ba mươi ảnh nối nhau. **Render** (dựng) là bước tính ra từng khung và ghép thành tệp. **CLI** là công cụ dùng bằng cách gõ lệnh. **FFmpeg** là phần mềm miễn phí chuyên ghép ảnh và âm thanh thành video. **Chrome không giao diện** là trình duyệt chạy ngầm, không hiện cửa sổ, để máy chụp trang web.

Bạn không cần viết HTML để dùng, vì trợ lý viết thay. Nhưng hiểu mấy từ này giúp bạn biết khi trợ lý báo lỗi thì lỗi nằm ở đâu.

## Video viết bằng HTML

Một dự án HyperFrames có tệp `index.html` là khung chính; mỗi cảnh có thể nằm ở tệp riêng; ảnh, tiếng, phông chữ nằm trong thư mục `assets` [S5]. Mỗi phần tử có thời điểm bắt đầu và độ dài tính bằng giây ghi ngay trong trang [S1] [S5]. Ví dụ tiêu đề hiện ở giây thứ một, ở lại bốn giây; nhạc phát từ giây đầu. Chuyển động viết bằng các thư viện quen thuộc như GSAP, Lottie hay Three.js [S1].

Khi dựng, máy đưa dòng thời gian đến đúng từng khung trong Chrome không giao diện, chụp lại, rồi FFmpeg mã hoá [S1]. Vì nó nhảy đến đúng thời điểm thay vì quay màn hình, máy nhanh hay chậm không làm video giật khác nhau, và dựng lại ra cùng kết quả [S1].

README so mình với Remotion, một công cụ làm video bằng mã viết theo React. Khác biệt chính là HyperFrames dùng HTML thường, không cần bước đóng gói, còn Remotion dùng thành phần React [S1]. README cũng ghi HyperFrames lấy cảm hứng từ Remotion [S1]. Đây là so sánh do chính dự án viết, nên đọc với sự dè dặt đó.

**Suy luận:** cách làm này hợp với video có chữ, hình khối, biểu đồ, giao diện phần mềm. Với phim cần diễn xuất và ánh sáng thật, mã không thay được máy quay; nó chỉ giúp cắt, chèn chữ và phụ đề lên cảnh bạn đã quay.

## Bốn cách dùng

README liệt kê bốn đường [S1]:

- **Studio trong trình duyệt:** không cần cài, không cần mã; đăng nhập tài khoản HeyGen miễn phí rồi mô tả hoặc thả cảnh quay vào.
- **Ứng dụng Studio:** cùng trình biên tập, cài trên Mac, Windows hoặc Linux; sửa bằng gõ chữ hoặc chỉ tay, dùng agent có sẵn hoặc Claude Code, Codex của bạn.
- **Agent lập trình hoặc CLI:** cài bộ kỹ năng rồi nhờ agent, hoặc tự gõ lệnh.
- **Trong khung chat Claude, ChatGPT hoặc Grok** (bản thử nghiệm): không cài gì; video dựng trong tài khoản HeyGen của bạn.

Chọn đường nào là chọn ai giữ tệp của bạn. Đường CLI giữ dự án trên máy. Đường khung chat và Studio trình duyệt đưa việc lên máy chủ; trang hỏi đáp nói rõ: dùng khung chat thì bạn không có thư mục dự án trên máy mình và không dùng Studio [S3]. **Suy luận:** với nội dung nội bộ chưa công bố, đi đường trên máy và hỏi công ty trước khi dùng đường còn lại.

## Vòng làm việc

Kỹ năng cho agent dạy một vòng làm: lập kế hoạch video, viết HTML hợp lệ, gắn chuyển động, thêm tiếng và hình, soát lỗi, xem thử rồi dựng [S1]. Lệnh `npx hyperframes check --json` báo phần lớn lỗi kèm dòng gợi ý sửa [S5]. Kỹ năng cũng dặn agent chỉ làm đúng điều được yêu cầu: không tự thêm giọng đọc hay đổi tỉ lệ khung. Có một ngoại lệ: với video kể chuyện dài hơn khoảng 15 giây, trợ lý sẽ thêm nhạc và tiếng động; muốn im lặng thì nói rõ [S5]. Nếu bạn mới hỏi hoặc còn đang cân nhắc, trợ lý chỉ trả lời hoặc gợi ý, chưa sửa tệp [S5].

Điều này đáng cho người dùng biết vì bạn có thể đòi đúng như vậy: xem bản xem trước, góp ý, rồi mới dựng. Bước xem trước rẻ; bước dựng tốn thời gian máy, và với dịch vụ trả phí thì tốn tiền.

**Suy luận:** đừng tin kết quả chỉ vì soát lỗi báo sạch. Máy kiểm được chữ tràn hay độ tương phản, không kiểm được câu chữ có đúng không. Hãy xem hết video bằng mắt và nghe hết bằng tai trước khi gửi.

## Làm được gì

Bảng trong README nêu các loại việc [S1]:

- **Mạng xã hội:** video từ cảnh bạn tự quay, có phụ đề; tập podcast video cắt theo người đang nói.
- **Giới thiệu sản phẩm:** hướng dẫn, công bố tính năng, làm từ trang web hoặc bản ghi màn hình.
- **Giải thích:** từ chủ đề hay kịch bản; kênh không cần người xuất hiện trước máy quay.
- **Số liệu và trình chiếu:** biểu đồ, bản đồ động, bài trình chiếu có chế độ người nói.
- **Dành cho người làm phần mềm và thiết kế:** video giải thích một thay đổi trong mã, chuyển động từ tệp Figma, chuyển một dự án Remotion sang.

Ngoài ra có kho khối dựng sẵn: README của kỹ năng ghi khoảng 450 khối và thành phần như hiệu ứng chuyển cảnh, tiêu đề, phụ đề, biểu đồ, cài vào dưới dạng mã sửa được [S1]. **Suy luận:** kho lớn giúp nhanh, nhưng nhiều video dùng cùng khối sẽ trông giống nhau. Chọn ít, sửa màu và nhịp theo thương hiệu của bạn.

## Một ví dụ: yêu cầu mơ hồ và yêu cầu rõ

Người viết đặt ra ví dụ để dễ hình dung, không phải kết quả chạy thật. Chị chủ quán bánh muốn video 15 giây báo đợt đặt bánh cuối năm. Yêu cầu mơ hồ kiểu “làm video đẹp cho quán” khiến trợ lý phải đoán: đẹp theo ai, giá nào, đặt ở đâu. Nó có thể bịa ra chi tiết nghe hợp lý.

Yêu cầu rõ hơn: video dọc 15 giây, cho khách quen trên mạng xã hội; nói ba điều: nhận đặt đến ngày nào, hai loại bánh, cách đặt; chữ lấy đúng như sau; dùng ba ảnh trong thư mục; không giọng đọc; cho tôi xem trước rồi mới dựng. Trang hướng dẫn của dự án cũng khuyên nêu mục tiêu, người xem, vài chi tiết cụ thể và chữ chính xác trong ngoặc kép [S4].

Với yêu cầu rõ, việc kiểm cũng dễ: đối chiếu ngày, tên bánh và cách đặt với điều bạn đã viết.

## Miễn phí và trả tiền

Theo trang hỏi đáp, dựng video trên máy của bạn miễn phí và không cần tài khoản; gói của trợ lý AI bạn dùng và các tính năng chạy trên máy chủ HeyGen, như giọng đọc, hình đại diện và dựng trên đám mây, tính tiền qua tài khoản riêng của chúng [S3]. Studio miễn phí có gói Free gồm giọng đọc, phụ đề, nhạc và tiếng động, cùng 3 đoạn video AI mỗi tháng; gói Pro giá 25 USD một tháng thêm các mô hình video, ảnh, giọng và nhạc loại cao, làm video theo phong cách một video bạn tải lên, và xuất trên đám mây không giới hạn [S3]. README ghi tài khoản web mới được tới 20.000 tín dụng một lần, còn gói Pro có 25.000 tín dụng mỗi tháng [S1]. Giá và hạn mức có thể đổi; xem trang gói trước khi quyết.

Có một chi tiết người dùng nên biết. Tệp kỹ năng về hình và tiếng dặn agent lên kế hoạch cho kết quả tốt nhất, không tự đổi sang thứ rẻ hơn nếu bạn chưa yêu cầu tiết kiệm, và **không tự nói giá hay ước tính chi phí** [S6]. **Tín dụng** là đơn vị tính tiền của dịch vụ. Nhưng nếu bạn đặt mức tối đa (trần tín dụng), agent ghi mức đó vào một tệp và lệnh trả phí vượt mức sẽ bị từ chối; riêng với GPT Image và H3, số dùng để so với mức tối đa là ước tính có cộng thêm 10% [S6].

Vì vậy, **suy luận:** trước khi để agent tạo giọng, ảnh hay clip, hãy nói số tín dụng tối đa, và hỏi nó định gọi dịch vụ trả phí nào. Đừng cho rằng im lặng nghĩa là miễn phí. Giọng đọc còn có lựa chọn chạy trên máy bằng `npx hyperframes tts` [S6].

## Dữ liệu sử dụng gửi đi

Công cụ gửi dữ liệu sử dụng về hãng [S7]. Với CLI gồm tên lệnh và kết quả, hiệu năng dựng, tên lỗi, khối đã thêm, kỹ năng đã cài, thông tin máy như hệ điều hành, bộ nhớ, phiên bản, và tên agent đang điều khiển. Hãng nói không gửi đường dẫn tệp, tên dự án, nội dung, câu lệnh bạn gõ cho AI hay video [S7]. Dữ liệu đến PostHog ở Mỹ, không lưu địa chỉ IP kèm theo [S7].

Đăng nhập tài khoản HeyGen thì dữ liệu được gắn với tài khoản qua một mã suy từ tên đăng nhập, nên **không còn ẩn danh** [S7]. Ở EU, khu vực kinh tế châu Âu, Anh và Thuỵ Sĩ, mặc định tắt cho đến khi bạn đồng ý; công cụ đoán bạn ở đâu dựa vào múi giờ của máy, và máy đặt giờ quốc tế UTC cũng được xếp vào nhóm tắt sẵn [S7]. Nơi khác bật sau thông báo lần đầu [S7]. **Suy luận:** máy đặt giờ Việt Nam thuộc nhóm “nơi khác”.

Ngoài ra, tệp kỹ năng dặn agent nói một lần rằng nó sẽ gửi một ghi chú sử dụng, gắn với tài khoản nếu đã đăng nhập, và gửi trừ khi bạn nói không [S5] [S6]. Trả lời “không” là đủ để bỏ ghi chú đó.

Cách tắt: chạy `npx hyperframes telemetry disable`, hoặc đặt biến môi trường `HYPERFRAMES_NO_TELEMETRY=1` hay `DO_NOT_TRACK=1` [S7]. Kiểm lại bằng `npx hyperframes telemetry status`.

## Bản quyền và người thật

Giấy phép Apache 2.0 áp cho phần mềm. Phông chữ, nhạc, cảnh quay bạn đưa vào giữ giấy phép riêng của chúng [S3]. Kỹ năng làm phỏng theo một video có sẵn dặn chỉ làm với video mà người dùng có quyền sử dụng, và đây là tính năng thuộc gói Pro [S8]. Câu dặn trong tệp không kiểm được quyền thay bạn.

Phần còn lại là **suy luận**, không phải tư vấn pháp lý. Công cụ có hình đại diện nói được và sao chép giọng [S6]. Dùng mặt hay giọng người thật khi chưa được đồng ý có thể gây hại cho họ và rắc rối cho bạn. Xin đồng ý bằng văn bản, ghi rõ dùng vào việc gì, và nói cho người xem biết khi nội dung do AI tạo. Đừng dựng lời mà người đó không nói.

## Cài đặt

Với agent lập trình, chạy `npx skills add heygen-com/hyperframes` và chọn nhóm **Core Skills** [S1]. Lưu ý một điểm: chạy lệnh này ở chế độ không tương tác, ví dụ do agent tự chạy, mà không chỉ định kỹ năng thì cài cả 10 kỹ năng, gồm cả kỹ năng cộng đồng [S1]. Muốn chỉ bộ lõi trong tình huống đó, dùng `npx hyperframes skills update` [S1]. Claude Code và Codex còn có cách cài qua plugin [S1].

README cảnh báo kỹ năng cộng đồng ở kho riêng do cộng đồng duy trì, hãy xem lại trước khi dùng [S1]. **Suy luận:** kỹ năng là lời dặn mà agent sẽ làm theo trên máy bạn, nên đọc nó như đọc một đoạn mã lạ.

## Phản biện

- **Lợi ích của hãng:** công cụ mở nhưng nhiều tính năng hay dẫn về tài khoản và gói trả phí của HeyGen [S3].
- **Chất lượng vẫn cần gu:** mã làm được chuyển động, không quyết được câu nào đáng nói.
- **Máy móc:** dựng trên máy cần Chrome chạy ngầm và FFmpeg; máy yếu sẽ chậm (suy luận).
- **Đổi nhanh:** chính sách bảo mật ghi hỗ trợ phiên bản dạng 0.x, tức dự án chưa đến bản 1.0 [S10].
- **Số liệu quảng bá** trên README do hãng viết, người viết không kiểm [S1].

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử nếu bạn làm video lặp lại có cùng khuôn, như bản tin hằng tuần, video công bố tính năng, biểu đồ động từ số liệu; hoặc bạn đã quen nhờ agent làm việc trên máy. Không cần nếu cả năm chỉ làm một video gia đình, hay cần dựng phim điện ảnh; một ứng dụng dựng video thường sẽ nhanh hơn. Thử công bằng: làm lại một video ngắn bạn từng làm tay, ghi thời gian, số lần sửa và tiền đã tốn, rồi so.

## Điều cần nhớ

- Video là một trang web được chụp từng khung; bạn giữ dự án để sửa.
- Dựng trên máy miễn phí; hình, giọng, clip AI có thể tốn tín dụng, hãy đặt trần.
- Công cụ gửi dữ liệu sử dụng; tắt được bằng một lệnh.
- Chỉ dùng video, nhạc, mặt, giọng mà bạn có quyền.

## Lưu ý

Bài đọc tài liệu và tệp kỹ năng ở bản ngày 24/12/2026, không cài, không dựng video, không đăng ký, không thử dịch vụ trả phí. Mô tả về hành vi của agent lấy từ tệp chỉ dẫn, không từ quan sát agent chạy thật. Giá, hạn mức, điều khoản dữ liệu có thể đổi sau ngày đọc; đối chiếu trang chính thức trước khi trả tiền. Bài không phải tư vấn pháp lý về bản quyền hay quyền hình ảnh.

## Nguồn tham khảo

- [S1] [heygen-com/hyperframes — README.md, 2026](https://github.com/heygen-com/hyperframes/blob/78b699d7e796bc679f8b03d189af2df3194028ce/README.md)
- [S2] [heygen-com/hyperframes — LICENSE, 2026](https://github.com/heygen-com/hyperframes/blob/78b699d7e796bc679f8b03d189af2df3194028ce/LICENSE)
- [S3] [heygen-com/hyperframes — docs/faq.mdx, 2026](https://github.com/heygen-com/hyperframes/blob/78b699d7e796bc679f8b03d189af2df3194028ce/docs/faq.mdx)
- [S4] [heygen-com/hyperframes — docs/quickstart.mdx, 2026](https://github.com/heygen-com/hyperframes/blob/78b699d7e796bc679f8b03d189af2df3194028ce/docs/quickstart.mdx)
- [S5] [heygen-com/hyperframes — skills/hyperframes/SKILL.md, 2026](https://github.com/heygen-com/hyperframes/blob/78b699d7e796bc679f8b03d189af2df3194028ce/skills/hyperframes/SKILL.md)
- [S6] [heygen-com/hyperframes — skills/media-use/SKILL.md, 2026](https://github.com/heygen-com/hyperframes/blob/78b699d7e796bc679f8b03d189af2df3194028ce/skills/media-use/SKILL.md)
- [S7] [heygen-com/hyperframes — docs/privacy.mdx, 2026](https://github.com/heygen-com/hyperframes/blob/78b699d7e796bc679f8b03d189af2df3194028ce/docs/privacy.mdx)
- [S8] [heygen-com/hyperframes — skills/reverse-any-video/SKILL.md, 2026](https://github.com/heygen-com/hyperframes/blob/78b699d7e796bc679f8b03d189af2df3194028ce/skills/reverse-any-video/SKILL.md)
- [S9] [heygen-com/hyperframes — GitHub API (113.253 sao, 10.683 fork, ngày 24/12/2026), 2026](https://github.com/heygen-com/hyperframes)
- [S10] [heygen-com/hyperframes — SECURITY.md, 2026](https://github.com/heygen-com/hyperframes/blob/78b699d7e796bc679f8b03d189af2df3194028ce/SECURITY.md)
