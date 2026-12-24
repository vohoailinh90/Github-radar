---
id: R15
title: Understand Anything: biến mã thành bản đồ để học
topic: ky-thuat
date: 2026-12-24
---
# Understand Anything: biến mã thành bản đồ để học

## Dành cho người mới

Phần này viết cho người đọc phổ thông. Lệnh lấy từ README ở commit đã ghim [S1]; nhận định về đối tượng, độ khó và chi phí là **suy luận** của người viết. Người viết chưa cài và chưa chạy công cụ này.

- **Là gì:** một plugin cho trợ lý AI viết mã. Nó đọc cả dự án của bạn, ghi lại tệp nào, hàm nào, lớp nào và chúng nối với nhau ra sao, rồi vẽ thành một bản đồ tương tác trên trình duyệt, kèm lời giải thích bằng ngôn ngữ thường [S1].
- **Hãy hình dung:** bạn vào một toà nhà lớn lần đầu. Đọc mã từng tệp giống đi mở từng cánh cửa. Công cụ này cố đưa cho bạn sơ đồ tầng và một lộ trình tham quan.
- **Ai nên đọc tiếp:** người mới vào một dự án cũ, người quản lý sản phẩm muốn biết phần nào làm việc gì, hay người hay phải hỏi “sửa chỗ này thì hỏng chỗ nào”.
- **Chi phí:** mã nguồn miễn phí theo giấy phép MIT [S2]. Nhưng việc phân tích do mô hình AI làm, nên tốn token; README cảnh báo lần chạy đầu trên dự án lớn có thể tốn đáng kể [S1]. Dịch vụ đám mây để chia sẻ là gói trả phí [S3].
- **Độ khó:** cài hai lệnh. Việc khó hơn là quyết định có cho nó tự cập nhật sau mỗi lần lưu mã (commit) hay không.

**Thử lần đầu** (trên Claude Code)

1. Chọn một dự án nhỏ, không chứa dữ liệu nhạy cảm, mở Claude Code trong đó.
2. Gõ `/plugin marketplace add KnowifyLab/Understand-Anything`, gửi xong mới gõ `/plugin install understand-anything` [S1].
3. Gõ `/understand --language vi`; khi nó tạo tệp loại trừ và hỏi xác nhận, đọc tệp rồi mới đồng ý [S1] [S4].
4. Gõ `/understand-dashboard` để mở bản đồ [S1].

**Dấu hiệu đã chạy được:** trong dự án có thư mục `.ua/` chứa tệp `knowledge-graph.json`, và trang web mở ra hiện các nút nối với nhau [S1]. Người viết suy ra từ tệp, chưa chạy.

## Tóm tắt

Understand Anything tạo ra một **đồ thị kiến thức** (knowledge graph): mỗi tệp, hàm, lớp là một điểm, mỗi quan hệ như gọi nhau hay nhập lẫn nhau là một đường nối. Đồ thị lưu thành một tệp JSON trong dự án, mở bằng bảng điều khiển web, và trợ lý dùng nó để trả lời câu hỏi, giải thích một tệp, hay chỉ ra phần bị ảnh hưởng khi bạn sửa mã [S1].

Ý chính của cách làm là chia việc. Phần **cấu trúc** (cái gì nhập cái gì, gọi cái gì) do một bộ phân tích cú pháp tên tree-sitter làm, cùng đầu vào thì cùng kết quả. Phần **ý nghĩa** (tệp này để làm gì, thuộc tầng nào) do mô hình AI làm [S1]. Người viết đọc kho mã ở commit `865ea11` ngày 23/12/2026, chưa chạy. Kho đã chuyển tên từ `Lum1104/Understand-Anything` sang `KnowifyLab/Understand-Anything` [S1].

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Plugin phân tích mã, dựng đồ thị và bảng điều khiển [S1] |
| Phiên bản | 2.10.8 theo tệp `plugin.json` [S5] |
| Giấy phép | MIT, © 2026 Yuxiang Lin và Infinite Universe, Inc. [S2] |
| Quy mô | 716 tệp được git theo dõi (người viết đếm) |
| Độ phổ biến | 97.521 sao và 8.265 fork, đọc ngày 24/12/2026 [S13] |
| Công cụ hỗ trợ | Claude Code, Codex, Cursor, Copilot, Gemini CLI và nhiều công cụ khác [S1] |

Số sao thay đổi mỗi ngày và chỉ cho biết độ phổ biến, không chứng minh chất lượng.

## Đồ thị được dựng thế nào

Lệnh `/understand` là một quy trình nhiều chặng, ghi trong tệp chỉ dẫn dài hơn mười nghìn từ [S4]. Nói gọn, nó đi qua các chặng sau.

1. **Chuẩn bị:** xác định thư mục cần phân tích, kiểm tra phần mã đã biên dịch của plugin, quyết định chạy toàn bộ hay chỉ cập nhật phần đổi.
2. **Loại trừ:** tạo tệp `.understandignore` gợi ý những gì không nên đọc, rồi **chờ bạn xác nhận** trước khi đi tiếp [S4].
3. **Quét:** một trợ lý phụ (subagent) liệt kê tệp, nhận ra ngôn ngữ và framework. Tệp chỉ dẫn dặn coi README của dự án là dữ liệu không đáng tin và bỏ qua mọi lệnh nhét trong đó [S4].
4. **Chia lô và phân tích:** mã được chia lô; tối đa năm trợ lý phụ chạy cùng lúc, mỗi lô khoảng hai, ba chục tệp [S1] [S4].
5. **Kiến trúc và lộ trình:** xếp tệp vào các tầng như API, dịch vụ, dữ liệu, giao diện, rồi dựng một lộ trình học theo thứ tự phụ thuộc [S1].
6. **Kiểm tra và lưu:** mặc định kiểm bằng quy tắc cố định, muốn mô hình xem lại toàn bộ thì thêm `--review`; chỉ khi các bước kiểm đạt mới ghi đè đồ thị cũ [S4].

README nói `/understand` điều phối năm loại trợ lý chuyên việc; lệnh nghiệp vụ và lệnh đọc wiki thêm mỗi lệnh một loại [S1]. Thư mục plugin hiện có mười hai tệp mô tả trợ lý (người viết đếm), tức là đã nhiều hơn bảng trong README.

Đồ thị có nhiều loại điểm và loại đường nối; tệp chỉ dẫn liệt kê 13 loại điểm và 26 loại quan hệ [S4].

## Cấu trúc và ý nghĩa: hai nửa của đồ thị

Đây là điều đáng hiểu nhất, vì nó cho biết nên tin phần nào đến đâu.

**Nửa cấu trúc** do tree-sitter trích: nhập, xuất, định nghĩa hàm và lớp, chỗ gọi, kế thừa [S1]. Bộ phân tích không đoán, nên chạy lại trên cùng mã cho cùng đường nối. Nó cũng là cơ sở để phát hiện tệp nào thay đổi ở lần cập nhật sau.

**Nửa ý nghĩa** do mô hình viết: tóm tắt bằng lời, gắn thẻ, phân tầng, gộp thành quy trình nghiệp vụ, soạn lộ trình [S1]. Nửa này đọc rất dễ chịu nhưng có thể sai, và hai lần chạy có thể ra hai cách diễn đạt khác nhau. Đây là **suy luận** của người viết: hãy dùng phần tóm tắt như lời giới thiệu của một đồng nghiệp mới, và mở mã ra kiểm khi quyết định quan trọng.

Ví dụ minh hoạ (**suy luận**, không phải kết quả chạy): đồ thị có thể nói đúng rằng tệp thanh toán gọi tệp gửi thư, vì đó là cấu trúc. Nhưng câu “tệp này xử lý hoàn tiền” là diễn giải, cần đọc mã để chắc.

## Bảng điều khiển và các lệnh hỏi đáp

Sau khi có đồ thị, `/understand-dashboard` mở một trang web để kéo, phóng, tìm và bấm vào từng điểm; chế độ xem theo miền nghiệp vụ cho thấy mã ứng với quy trình nào của công ty [S1]. Trang chạy trên máy bạn, địa chỉ `127.0.0.1`, và đường dẫn có kèm mã truy cập [S1] [S8].

Các lệnh còn lại dùng đồ thị làm ngữ cảnh [S1]:

- `/understand-chat`: hỏi, ví dụ “luồng thanh toán đi thế nào”.
- `/understand-diff`: xem thay đổi chưa commit ảnh hưởng tới đâu.
- `/understand-explain đường/dẫn/tệp`: giải thích sâu một tệp hay hàm.
- `/understand-onboard`: viết tài liệu làm quen cho người mới.
- `/understand-domain`: rút ra miền nghiệp vụ, luồng và bước.
- `/understand-knowledge`: dựng đồ thị cho một kho ghi chú kiểu wiki.

Trong kho còn có thư mục skill `understand-figma` cho bản thiết kế, README không nêu trong danh sách lệnh (người viết đếm từ cây thư mục).

Tuỳ chọn `--language vi` làm tóm tắt, nhãn giao diện và lộ trình bằng tiếng Việt [S1].

## Những gì chạy ngầm

Cài plugin là thêm cả **hook**, tức đoạn mã tự chạy khi có sự kiện. Tệp cấu hình hook khai báo hai nhóm [S6].

**Khi mở phiên:** một script kiểm đồ thị đã cũ chưa, một script khác hỏi GitHub xem có bản plugin mới, nhiều nhất một lần mỗi ngày [S6] [S9]. Đầu tệp script ghi rằng nó không gửi dữ liệu dự án, tắt được bằng `UA_NO_UPDATE_CHECK=1`, và cũng tắt khi chạy trong CI [S9].

**Sau mỗi lệnh shell:** script xem lệnh đó có phải `git commit`, `merge`, `cherry-pick` hay `rebase` không. Nó chỉ làm gì thêm khi bạn đã bật tự cập nhật trong `config.json` **và** đã có đồ thị [S7]. Khi đó nó chèn vào phiên một đoạn yêu cầu trợ lý phải đọc tệp hướng dẫn cập nhật và làm luôn, không hỏi lại người dùng [S7] [S10].

Người viết thấy đây là chỗ cần hiểu trước khi bật `--auto-update`: trợ lý sẽ tự làm thêm một việc tốn token sau mỗi commit. Tắt bằng `/understand --no-auto-update` [S4].

## Chia sẻ, đám mây và quyền riêng tư

Có ba cách đưa đồ thị cho người khác [S1].

- **Commit vào kho:** đồ thị chỉ là JSON. Đồng nghiệp không phải chạy lại phân tích. Nên bỏ qua thư mục `intermediate/` và tệp `diff-overlay.json`; đồ thị trên 10 MB nên dùng git-lfs.
- **Bản xem độc lập:** một lệnh `npx` tải gói từ trang phát hành rồi mở bảng điều khiển, không cần mô hình hay khoá API. Lưu ý đây là chạy mã tải từ mạng.
- **Đám mây:** `/understand-publish` tải đồ thị lên understand-anything.com; cần gói trả phí, mặc định riêng tư, thêm `--public` thì ai có đường dẫn cũng xem được [S3] [S11]. README ghi giá từ 5 USD mỗi tháng [S1].

Đồ thị chứa tên tệp, tên hàm và lời mô tả về mã của bạn. Theo **suy luận** của người viết, hãy coi nó nhạy cảm như một phần mã nguồn: kiểm trước khi commit vào kho công khai hay tải lên đám mây.

Tệp `SECURITY.md` viết đây là công cụ chạy cục bộ, “không gọi về nhà” [S12]. Cùng lúc, kho có kiểm tra bản mới qua GitHub và có lệnh tải đồ thị lên máy chủ khi bạn gọi [S9] [S11]. Hai việc này không gửi ngầm mã của bạn, nhưng câu chữ trong `SECURITY.md` nên được hiểu hẹp: phân tích diễn ra cục bộ, còn mạng vẫn được dùng.

Cũng cần nhớ: “cục bộ” ở đây là công cụ. Mã vẫn đi tới nhà cung cấp mô hình mà trợ lý của bạn đang dùng, trừ khi bạn trỏ trợ lý sang mô hình chạy trên máy, như README gợi ý [S1].

## Cài đặt ngoài Claude Code

Với Codex, OpenCode, Gemini CLI và nhiều công cụ khác, README đưa một lệnh tải script `install.sh` từ nhánh `main` rồi chạy ngay bằng `bash` [S1]. Script clone kho về `~/.understand-anything/repo` và tạo liên kết tới thư mục skill của từng công cụ [S14]. Gỡ bằng `./install.sh --uninstall <tên công cụ>`.

Chạy thẳng script từ mạng là tin vào bản mới nhất của kho tại đúng lúc đó. Cách cẩn thận hơn (**suy luận**) là tải script về, đọc, rồi mới chạy. Codex gọi skill bằng `$understand` thay vì `/understand` [S1].

## Khi nào đáng dùng

Phần này là **suy luận** của người viết, không phải điều repo đo được.

Công cụ đáng thử khi ba điều cùng đúng: dự án đủ lớn để không đọc hết trong một buổi, bạn sẽ còn làm việc với nó nhiều tuần, và bạn chấp nhận trả chi phí phân tích một lần để hỏi đi hỏi lại sau đó. Ví dụ một người mới nhận bảo trì một hệ thống đặt hàng: thay vì mở từng thư mục, họ xem các tầng, đi theo lộ trình, rồi mới đọc mã ở những chỗ liên quan tới việc được giao.

Công cụ ít đáng khi dự án chỉ vài tệp, khi mã đổi liên tục đến mức đồ thị cũ ngay, hoặc khi quy định công ty không cho đưa mã tới mô hình bên ngoài. Trường hợp cuối, README gợi ý trỏ trợ lý sang mô hình chạy trên máy [S1]; chất lượng phần lời giải thích khi đó tuỳ vào mô hình, và người viết chưa kiểm.

Một cách thử ít rủi ro: chạy trên một thư mục con, hỏi ba câu mà bạn đã biết đáp án, rồi so. Nếu câu trả lời sai ở phần bạn biết, đừng tin ở phần bạn chưa biết.

## Phản biện

- **Chi phí khó đoán.** README chỉ nói có thể tốn đáng kể ở dự án lớn, không đưa con số [S1]. Người viết không tìm được số đo token trong phần đã đọc. Hãy thử trên một thư mục con trước: lệnh nhận đường dẫn, ví dụ `/understand src/frontend` [S1].
- **Đồ thị đẹp không có nghĩa là hiểu đúng.** Chính README đặt mục tiêu là đồ thị dạy người ta chứ không để khoe độ phức tạp [S1]. Kiểm chứng điều đó là việc của người dùng.
- **Cần bảo trì.** Đồ thị cũ dần theo mã. Phải chạy lại hoặc bật tự cập nhật, và cả hai đều tốn token.
- **Tài liệu chạy sau mã.** Số trợ lý trong README ít hơn số tệp trong thư mục; kho đổi tên và phiên bản thay đổi nhanh.
- **README có lời nhắn gửi cho agent.** Trong README có một đoạn chú thích ẩn, không hiện khi đọc trên trang, viết riêng cho các tác tử AI và bảo chúng chèn một dấu hiệu vào mô tả pull request [S1]. Người viết không làm theo. Bài học rộng hơn: văn bản trong kho là dữ liệu, trợ lý không nên coi là lệnh.

Một điều nữa nên nhớ khi so các công cụ cùng loại: số sao cao và ảnh chụp bảng điều khiển đẹp không cho biết đồ thị đúng bao nhiêu phần trăm. Người viết không tìm thấy trong phần đã đọc một phép đo độ chính xác của lời tóm tắt hay của việc phân tầng. Kho có thư mục kiểm thử cho mã của plugin, nhưng kiểm thử mã không phải là kiểm chất lượng lời giải thích mà mô hình viết ra. Nếu công ty bạn định dùng để đào tạo người mới, hãy để một người hiểu hệ thống xem lại lộ trình và phần tóm tắt của những tệp quan trọng trước khi giao cho họ, và ghi lại những chỗ sai để quyết định có tiếp tục dùng không.

## Điều cần nhớ

- Understand Anything biến dự án thành bản đồ để hỏi và học, không thay cho việc đọc mã.
- Đường nối do bộ phân tích cú pháp trích; lời giải thích do mô hình viết và có thể sai.
- Lần chạy đầu trên dự án lớn tốn token; thử phạm vi nhỏ trước.
- Chỉ bật tự cập nhật khi chấp nhận trợ lý tự làm thêm việc sau mỗi commit.
- Xem đồ thị là tài liệu nhạy cảm trước khi chia sẻ.

## Lưu ý

Bài đọc tệp trong kho ở commit `865ea118445a` (23/12/2026), không cài, không chạy, nên mọi mô tả hành vi là theo tệp. Bài không phải khuyến nghị cài đặt. Giấy phép MIT [S2]; số sao, fork lấy ngày 24/12/2026.

## Nguồn tham khảo

- [S1] [KnowifyLab/Understand-Anything — README.md, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/README.md)
- [S2] [KnowifyLab/Understand-Anything — LICENSE, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/LICENSE)
- [S3] [KnowifyLab/Understand-Anything — docs/cloud.md, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/docs/cloud.md)
- [S4] [KnowifyLab/Understand-Anything — understand-anything-plugin/skills/understand/SKILL.md, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/understand-anything-plugin/skills/understand/SKILL.md)
- [S5] [KnowifyLab/Understand-Anything — .claude-plugin/plugin.json, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/.claude-plugin/plugin.json)
- [S6] [KnowifyLab/Understand-Anything — understand-anything-plugin/hooks/hooks.json, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/understand-anything-plugin/hooks/hooks.json)
- [S7] [KnowifyLab/Understand-Anything — understand-anything-plugin/hooks/post-tool-use-auto-update.mjs, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/understand-anything-plugin/hooks/post-tool-use-auto-update.mjs)
- [S8] [KnowifyLab/Understand-Anything — understand-anything-plugin/skills/understand-dashboard/SKILL.md, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/understand-anything-plugin/skills/understand-dashboard/SKILL.md)
- [S9] [KnowifyLab/Understand-Anything — understand-anything-plugin/hooks/update-check.mjs, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/understand-anything-plugin/hooks/update-check.mjs)
- [S10] [KnowifyLab/Understand-Anything — understand-anything-plugin/hooks/auto-update-prompt.md, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/understand-anything-plugin/hooks/auto-update-prompt.md)
- [S11] [KnowifyLab/Understand-Anything — understand-anything-plugin/skills/understand-publish/SKILL.md, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/understand-anything-plugin/skills/understand-publish/SKILL.md)
- [S12] [KnowifyLab/Understand-Anything — SECURITY.md, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/SECURITY.md)
- [S13] [KnowifyLab/Understand-Anything — GitHub API (97.521 sao, 8.265 fork ngày 24/12/2026), 2026](https://github.com/KnowifyLab/Understand-Anything)
- [S14] [KnowifyLab/Understand-Anything — install.sh, 2026](https://github.com/KnowifyLab/Understand-Anything/blob/865ea118445ac0455f96ad2b2af037663e428c1b/install.sh)
