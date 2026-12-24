---
id: R31
title: OpenMontage: xưởng video do trợ lý AI điều phối
topic: ky-thuat
date: 2026-12-24
---
# OpenMontage: xưởng video do trợ lý AI điều phối

## Dành cho người mới

OpenMontage không tự làm video. Trợ lý AI của bạn làm, theo quy trình viết sẵn trong OpenMontage, còn bạn duyệt.

**Vài từ dùng trong bài** (giải thích của người viết): **agent** hay trợ lý AI là phần mềm trò chuyện được và tự làm một số việc trên máy, như đọc tệp hay chạy lệnh. **Kỹ năng** (skill) là tệp chỉ dẫn để trợ lý làm theo. **Kho** là thư mục dự án công khai trên GitHub; **README** là trang giới thiệu của kho; **fork** là bản sao kho của người khác. **Quy trình** (pipeline) là chuỗi bước cố định: tìm hiểu, đề xuất, kịch bản, chia cảnh, làm tư liệu, dựng, ghép. **Khoá API** là mã bí mật cho phép công cụ gọi một dịch vụ và tính tiền vào tài khoản của bạn. **Lồng tiếng máy** (TTS) là biến chữ thành giọng đọc. **Cảnh tư liệu** (stock) là ảnh, video có sẵn để dùng lại theo điều kiện của nguồn. **GPU** là card đồ hoạ; có nó thì một số mô hình chạy trên máy. **Cổng duyệt** là điểm mà công việc dừng lại đợi bạn đồng ý.

Trước khi đọc tiếp, hãy tách ba thứ hay bị lẫn: **trợ lý** là thứ bạn trò chuyện; **OpenMontage** là bộ hướng dẫn và công cụ nằm trong một thư mục; **dịch vụ trả phí** là các công ty bên ngoài mà công cụ có thể gọi. Tiền và dữ liệu đi theo thứ ba, nên biết mình đang dùng dịch vụ nào là biết mình đang trả cho ai.

Một video giải thích thường phải qua nhiều khâu: tìm hiểu đề tài, viết lời, chuẩn bị hình, lồng tiếng, chèn nhạc, dựng và kiểm. OpenMontage gói các khâu ấy thành quy trình viết sẵn để trợ lý lập trình của bạn làm theo, còn bạn duyệt ở các mốc [S1].

- **Là gì:** kho mã mở gồm quy trình, công cụ Python và tệp kỹ năng để agent sản xuất video [S1].
- **Cho ai:** người chịu cài phần mềm và dùng trợ lý như Claude Code, Codex, Cursor, Copilot hay Windsurf [S1]. Ai không muốn cài có ứng dụng OpenMontage Studio riêng của dự án [S1].
- **Giấy phép:** GNU AGPL phiên bản 3 [S2]. Khác với giấy phép rộng rãi như MIT, xem phần riêng bên dưới.

Bài đọc tệp ở bản ngày 18/12/2026; chỗ ghi **suy luận** là của người viết. Người viết chưa cài, chưa chạy và chưa dùng khoá dịch vụ nào.

## Tóm tắt

Dự án tự gọi mình là hệ thống làm video có trợ lý AI mã mở đầu tiên; người viết không kiểm lời đó [S1]. Ý chính: **không có chương trình điều phối**, chính trợ lý của bạn đọc bản kê quy trình và tệp kỹ năng rồi gọi công cụ Python [S1]. Ưu điểm là bạn đọc và sửa được luật chơi. Cái giá là việc tuân luật phụ thuộc vào trợ lý, và nhiều thứ cần kiểm lại bằng mắt, nhất là tiền.

## Thử lần đầu

Đường này cần gõ lệnh. **Cửa sổ lệnh** là nơi bạn gõ yêu cầu bằng chữ cho máy. 

1. Cài Python 3.10 trở lên, FFmpeg (ghép hình và tiếng), Node.js và một trợ lý lập trình [S1].
2. Tải kho: `git clone https://github.com/calesthio/OpenMontage.git` rồi `cd OpenMontage` [S1].
3. Chạy `make setup` để cài [S1].
4. Mở tệp `config.yaml` bằng trình soạn văn bản; ở mục `budget` (ngân sách), đổi dòng `mode` từ `warn` thành `cap` [S3].
5. Mở thư mục trong trợ lý và gõ: “Làm một video 45 giây giải thích vì sao trời xanh, không dùng khoá trả phí” [S1].

**Dấu hiệu thành công:** trợ lý trình kế hoạch và hỏi bạn duyệt trước khi tạo hình, rồi ra một tệp video mở được [S1] [S5].

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Quy trình và công cụ để agent làm video [S1] |
| Giấy phép | GNU AGPLv3 [S2] |
| Cần gì | Python 3.10+, FFmpeg, Node.js, trợ lý lập trình [S1] |
| Chi phí | Có đường không cần khoá; thêm khoá trả phí thì tính theo dịch vụ [S1] |
| Kho hiện nay | OpenMontageInc/OpenMontage [S9] |
| Phổ biến | 90.813 sao, 12.423 fork, đọc ngày 24/12/2026 [S9] |

Danh sách ảnh “top 30” ghi tên cũ `calesthio/OpenMontage`; tại ngày đọc, địa chỉ cũ vẫn tải được cùng một bản với địa chỉ mới.

## Cách nó hoạt động

README vẽ đường đi như sau: trợ lý đọc bản kê quy trình (YAML), đọc tệp kỹ năng cho từng khâu, gọi công cụ Python, tự xem lại, lưu trạng thái, trình bạn duyệt, kiểm trước khi ghép, dựng, rồi kiểm sau khi dựng [S1]. Mỗi quy trình đều theo trình tự tìm hiểu, đề xuất, kịch bản, chia cảnh, tư liệu, dựng, ghép [S1].

README liệt kê các loại quy trình: video giải thích, hoạt hình và đồ hoạ chuyển động, người dẫn ảo, phim quảng bá kiểu điện ảnh, cắt một video dài thành nhiều đoạn ngắn, phim tư liệu ghép cảnh, lồng tiếng và dịch, video từ podcast, ghi lại thao tác phần mềm, người nói trước máy quay [S1]. Các con số như hơn 100 công cụ, hơn 60 nhà cung cấp là do dự án công bố, người viết không đếm [S1].

Có một bảng theo dõi tên Backlot chạy trên máy bạn, chỉ nghe địa chỉ nội bộ `127.0.0.1` và từ chối yêu cầu mang tên máy khác [S7]. Nó hiện từng khâu, kịch bản, cảnh, chi phí mỗi tư liệu, và dùng làm cổng duyệt: trang cảnh được dừng lại để bạn xem trước khi dựng [S1].

Điểm khác so với dịch vụ “gõ một câu ra một clip” là có các khâu ở giữa để bạn can thiệp. Nếu kịch bản sai, sửa ở kịch bản rẻ hơn nhiều so với sửa sau khi đã tạo hình và giọng. Vì vậy (suy luận) hãy dành thời gian cho hai cổng đầu, đề xuất và kịch bản, rồi mới cho chạy phần tốn tiền.

README cũng cho biết có thể bắt đầu từ một video bạn thích, bằng liên kết YouTube, Reel, TikTok hoặc tệp trên máy: trợ lý phân tích lời, nhịp, cảnh, rồi đề xuất vài hướng khác nhau kèm ước tính chi phí và một mẫu thử trước khi làm đủ [S1]. **Suy luận:** học nhịp và cấu trúc thì được; chép nguyên hình, nhạc hay lời của người khác thì có thể vi phạm quyền của họ.

## Một ví dụ: video giải thích cho lớp học

Người viết đặt ra ví dụ này, không phải kết quả chạy thật. Một giáo viên muốn video 60 giây giải thích vì sao có mùa. Yêu cầu mơ hồ “làm video hay về mùa” để trợ lý tự chọn giọng, độ tuổi, độ dài và cách minh hoạ.

Yêu cầu rõ hơn: video ngang 60 giây cho học sinh lớp 6; ý chính là trục Trái Đất nghiêng, không phải khoảng cách tới Mặt Trời; chỉ dùng công cụ miễn phí; chữ tiếng Việt; dừng ở đề xuất và kịch bản cho tôi duyệt. Khi duyệt kịch bản, giáo viên đối chiếu câu chính với sách giáo khoa. README nói agent tìm trên web trước khi viết lời và ghi trích dẫn [S1]; **suy luận:** trích dẫn vẫn phải mở ra xem có nói điều đó thật không.

## Những gì làm được không cần khoá

README nêu: giọng đọc Piper chạy ngoại tuyến, cảnh mở từ Archive.org, NASA, Wikimedia Commons, công cụ dựng Remotion và HyperFrames, FFmpeg, phụ đề tự sinh [S1]. Pexels, Unsplash, Pixabay cần khoá nhà phát triển miễn phí [S1] [S6]. Kho cũng có lệnh chạy thử để dựng video mẫu không cần khoá [S1].

Thực tế (suy luận): “không tốn tiền” không có nghĩa là không tốn gì. Trợ lý lập trình bạn dùng vẫn tính theo gói của nó, máy của bạn làm phần dựng, và cài đặt có thể mất nhiều thời gian. Cảnh từ kho mở vẫn có điều kiện riêng cho từng tệp; hãy đọc giấy phép từng cảnh trước khi đăng.

## Thêm khoá thì được gì

Tệp `.env.example` liệt kê khoá cho nhiều dịch vụ: fal.ai cho hình và video, Kling, Google, ElevenLabs, OpenAI, Suno, Runway và nhiều nơi khác; mọi khoá đều tuỳ chọn [S6]. README đưa mức ước tính: có một nhà cung cấp hình hoặc video thì một video khoảng 0,15–1,50 USD, cấu hình đầy đủ khoảng 1–3 USD cho mỗi video [S1]. Đó là ước tính của dự án, không phải cam kết; giá dịch vụ đổi theo thời gian.

Hướng dẫn nhà cung cấp ghi rõ vài điều nên biết: khoá được cấu hình **không** chứng minh tài khoản có quyền dùng mô hình hay cho một báo giá; một số lệnh trả phí trả về chi phí trống khi nhà cung cấp không báo; và nếu gửi yêu cầu mà hết thời gian chờ thì đừng gửi lại trước khi kiểm bảng điều khiển của dịch vụ, kẻo trả tiền hai lần [S8].

Giữ khoá trong tệp `.env`, không dán vào khung chat, và tạo khoá riêng cho việc này để còn thu hồi (suy luận).

Một cách tiết kiệm (suy luận): làm bản nháp ngắn bằng công cụ miễn phí trước. Khi câu chuyện đã ổn, mới đổi sang giọng hay hình trả phí cho đúng những cảnh cần đẹp hơn. Trả tiền cho một kịch bản còn dở là cách tốn tiền nhanh nhất.

## Ngân sách: đọc kỹ chỗ này

README quảng cáo “không có hoá đơn bất ngờ”: ước tính trước khi chạy, hỏi duyệt khi một thao tác quá 0,50 USD, trần tổng mặc định 10 USD, ba chế độ là chỉ theo dõi, cảnh báo, và trần cứng [S1].

Tệp cấu hình đặt sẵn: trần tổng 10 USD, hỏi duyệt từ trên 0,50 USD, chế độ **cảnh báo** (`warn`) [S3]. Theo mã của bộ đếm tiền [S4]:

| Tình huống | Chế độ cảnh báo (mặc định) | Chế độ trần cứng (`cap`) |
|---|---|---|
| Vượt số tiền còn lại | Chỉ ghi cảnh báo, vẫn chạy tiếp | Bộ đếm chặn |
| Một thao tác trên 0,50 USD | Đòi duyệt | Đòi duyệt |
| Công cụ trả phí dùng lần đầu | Đòi duyệt | Đòi duyệt |

Có một điều kiện lớn: bộ đếm chỉ chặn được khi nó được gọi. Người viết tìm trong kho thì chỉ thấy các bài kiểm thử gọi nó; công cụ tạo hình, tiếng không tự gọi, mà trông vào trợ lý làm theo chỉ dẫn [S4] [S5]. Đây là kết quả tìm kiếm trong mã, không phải chạy thử, nên có thể sai. **Suy luận:** đừng coi con số 10 USD là rào chắn chắc chắn, kể cả khi đã đổi sang `cap`.

Cách làm an toàn (suy luận):

- Đổi `mode` thành `cap` trong `config.yaml`.
- Đặt hạn mức chi ở **tài khoản dịch vụ**, là chỗ duy nhất chặn được thật.
- Nạp ít tiền trước, dùng khoá riêng.
- Sau mỗi video, mở trang hoá đơn của dịch vụ để đối chiếu.

## Cổng duyệt của người

README nói đề xuất, kịch bản, bản chia cảnh, tư liệu và bước đăng đều dừng chờ bạn đồng ý, và trạng thái “xong” của khâu có cổng bị từ chối nếu không có ghi nhận duyệt [S1]. Hướng dẫn cho agent cũng dặn: nếu đường đã duyệt bị tắc, được tìm phương án khác nhưng không được chạy khi chưa được duyệt [S5].

Đây là điểm mạnh so với công cụ bấm một nút. Nhưng người duyệt phải đọc thật. Duyệt kịch bản thì kiểm từng con số và nguồn. Duyệt cảnh thì xem có hình người thật, nhãn hiệu, chữ sai hay không.

Mẹo nhỏ (suy luận): khi trợ lý trình ở cổng duyệt, yêu cầu nó nói rõ ba thứ: việc sắp làm, dịch vụ nào sẽ bị gọi, và ước tính tiền. Nếu nó không nói được một trong ba, chưa nên bấm đồng ý. Ghi lại quyết định vào một tệp ghi chú riêng để tuần sau còn nhớ vì sao mình chọn thế.

## Giấy phép AGPL nghĩa là gì

Phần này là **suy luận**, không phải tư vấn pháp lý. AGPL cho bạn dùng, sửa và chia sẻ. Khác giấy phép rộng rãi ở chỗ nếu bạn **sửa** phần mềm rồi cho người khác dùng qua mạng như một dịch vụ, bạn phải đưa mã nguồn bản sửa cho người dùng đó. Chạy trên máy mình để làm video cho công việc thì thường không vướng điều ấy. Nếu công ty định gói nó vào sản phẩm, hỏi người phụ trách pháp lý trước.

Giấy phép của phần mềm không tự động cho bạn quyền với nhạc, cảnh quay, mặt hay giọng trong video. Các thành phần đi kèm và dịch vụ gọi ra cũng có điều khoản riêng.

## Điều nên biết khi mở kho trong trợ lý

Kho mang sẵn tệp chỉ dẫn cho nhiều trợ lý (`CLAUDE.md`, `AGENTS.md`, `CODEX.md`, `.cursor`) cùng nhiều kỹ năng [S1]. Mở thư mục này là trợ lý đọc và làm theo chúng. **Suy luận:** hãy coi đó là cho một người lạ giao việc trên máy bạn: đọc qua, chạy trong một thư mục riêng, không để tệp mật bên cạnh, và giữ chế độ hỏi phép của trợ lý, đừng bật tự động chạy hết.

Một việc nữa nên làm trước khi giao việc dài: kiểm trợ lý của bạn đang được phép chạy lệnh nào mà không hỏi. Nếu nó được chạy mọi thứ, một chỉ dẫn viết sẵn trong kho có thể làm điều bạn không ngờ, ví dụ cài thêm gói hay tải tệp. Đó là lý do nên giữ chế độ hỏi phép cho đến khi bạn quen với cách kho này làm việc.

Trang giới thiệu có cả một đoạn viết cho agent tự động [S1]. Mọi câu “hãy làm” trong kho là của người viết kho, không phải lệnh của bạn.

## Điểm yếu cần biết

- **Nặng cài đặt:** Python, FFmpeg, Node.js và nhiều gói; người không quen dòng lệnh sẽ vất vả [S1].
- **Trợ lý là người thi hành:** quy trình là văn bản, trợ lý có thể bỏ bước [S1].
- **Chi phí khó đoán:** chế độ mặc định chỉ cảnh báo khi vượt trần [S3] [S4].
- **Số quảng bá** do dự án công bố, người viết không kiểm [S1].
- **Chất lượng** vẫn phụ thuộc đề tài, tư liệu và người duyệt.

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử nếu bạn làm video giải thích hay tư liệu thường xuyên, quen dùng trợ lý lập trình, muốn giữ được từng bước và sửa được quy trình. Không cần nếu chỉ cần cắt ghép vài đoạn điện thoại; một ứng dụng dựng video thường nhanh hơn. Thử công bằng: chạy đường không cần khoá cho một đề tài ngắn, ghi thời gian cài, số lần phải sửa và chất lượng, rồi mới quyết có nạp tiền.

Nếu chưa chắc, có thể tìm hiểu mà không cài gì: xem vài video mẫu và đọc một tệp quy trình để biết nó đòi bạn quyết những gì. Năm phút đọc đó cho biết cách làm việc này có hợp với bạn không.

## Điều cần nhớ

- Trợ lý làm theo quy trình viết sẵn; bạn duyệt ở các cổng.
- Có đường miễn phí; thêm khoá thì tốn tiền.
- Đổi ngân sách sang `cap` và đặt hạn mức ở tài khoản dịch vụ.
- Giấy phép AGPL: hỏi pháp lý nếu định làm dịch vụ từ bản đã sửa.

## Lưu ý

Bài đọc tệp ở bản ngày 18/12/2026, không cài, không chạy, không gọi dịch vụ trả phí. Số sao và fork lấy ngày 24/12/2026 và sẽ đổi. Giá trong bài là ước tính của dự án. Bài không phải tư vấn pháp lý về giấy phép, bản quyền hay quyền hình ảnh. Nếu lệnh trong bài không chạy, đọc hướng dẫn trong kho thay vì đoán thêm tuỳ chọn.

## Nguồn tham khảo

- [S1] [OpenMontageInc/OpenMontage — README.md, 2026](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/README.md)
- [S2] [OpenMontageInc/OpenMontage — LICENSE, 2026](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/LICENSE)
- [S3] [OpenMontageInc/OpenMontage — config.yaml, 2026](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/config.yaml)
- [S4] [OpenMontageInc/OpenMontage — tools/cost_tracker.py, 2026](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/tools/cost_tracker.py)
- [S5] [OpenMontageInc/OpenMontage — AGENT_GUIDE.md, 2026](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/AGENT_GUIDE.md)
- [S6] [OpenMontageInc/OpenMontage — .env.example, 2026](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/.env.example)
- [S7] [OpenMontageInc/OpenMontage — backlot/README.md, 2026](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/backlot/README.md)
- [S8] [OpenMontageInc/OpenMontage — docs/PROVIDERS.md, 2026](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/docs/PROVIDERS.md)
- [S9] [OpenMontageInc/OpenMontage — GitHub API (90.813 sao, 12.423 fork, ngày 24/12/2026), 2026](https://github.com/OpenMontageInc/OpenMontage)
