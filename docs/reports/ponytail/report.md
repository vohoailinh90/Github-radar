---
id: R14
title: Ponytail: dạy agent viết ít mã hơn mà vẫn làm trọn việc
topic: ky-thuat
date: 2026-12-24
---
# Ponytail: dạy agent viết ít mã hơn mà vẫn làm trọn việc

## Dành cho người mới

Phần này viết cho người đọc phổ thông. Lệnh lấy từ README ở commit đã ghim [S1]; nhận định về đối tượng, độ khó và chi phí là **suy luận** của người viết. Người viết chưa cài và chưa chạy bộ này.

- **Là gì:** một đoạn chỉ dẫn viết sẵn, gắn vào trợ lý AI viết mã, bảo nó chọn thay đổi nhỏ nhất mà vẫn làm trọn yêu cầu. Cốt lõi là một tệp chữ khoảng 600 từ; phần còn lại của repo dùng để nạp tệp đó vào nhiều công cụ khác nhau [S1] [S2].
- **Ai nên đọc tiếp:** người dùng Claude Code, Codex hay công cụ tương tự và thấy trợ lý hay viết dài, cài thêm thư viện hoặc thêm “phòng khi cần” mà không ai yêu cầu.
- **Chi phí:** miễn phí theo giấy phép MIT [S18]. Trợ lý đi kèm vẫn tính phí theo gói hoặc theo lượng dùng. Lệnh `/ponytail-task-to-pr` chạy nhiều vòng xem xét, mỗi vòng một trợ lý phụ mới, nên tốn thêm [S11].
- **Độ khó:** cài bằng hai lệnh. Việc khó hơn là hiểu rằng nó chạy tự động mỗi phiên và cần `node` trên máy.

**Thử lần đầu** (trên Claude Code)

1. Mở Claude Code trong một thư mục dự án thử, không phải dự án đang chạy thật. Máy cần có `node` [S5].
2. Trong khung trò chuyện, gõ `/plugin marketplace add DietrichGebert/ponytail`, gửi xong mới gõ tiếp `/plugin install ponytail@ponytail` như một tin riêng [S1].
3. Mở phiên mới và giao một việc nhỏ, ví dụ “thêm ô chọn ngày vào trang này” [S1].

**Dấu hiệu đã chạy được:** dòng chữ lúc mở phiên cho biết mức đang bật, và theo tệp chỉ dẫn, mỗi câu trả lời nên kết thúc bằng một hai dòng nêu điều đã bỏ qua hoặc chưa kiểm và rủi ro cần biết [S1] [S2]. Người viết suy ra từ tệp, chưa chạy.

**Nếu không thấy gì đổi:** gõ `/ponytail` để xem mức hiện tại; `/ponytail full` để bật lại [S1]. Chỉ cài từ `DietrichGebert/ponytail` trên GitHub hoặc gói `@dietrichgebert/ponytail` trên npm; README cảnh báo bản sao có tệp `.exe` hay `.dll` không phải của tác giả [S1].

**Từ cần biết:** **agent** (trợ lý): AI tự làm nhiều bước, như đọc mã rồi sửa. **plugin**: gói cài thêm cho công cụ. **hook**: đoạn lệnh công cụ tự chạy ở một thời điểm, ví dụ lúc mở phiên. **diff**: phần mã vừa thay đổi. **PR** (pull request): đề nghị gộp thay đổi vào nhánh chính. **subagent**: trợ lý phụ do trợ lý chính gọi ra.

## Tóm tắt

Ponytail trả lời câu hỏi: làm sao để trợ lý bớt viết mã thừa mà không cắt nhầm phần quan trọng? Tên lấy từ hình ảnh một lập trình viên lâu năm tóc đuôi ngựa, nhìn năm mươi dòng rồi thay bằng một dòng [S1]. Tác giả là Dietrich Gebert [S9]. Repo mô tả sản phẩm là “một prompt”: tệp `skills/ponytail/SKILL.md`, có bản gọn là `AGENTS.md`; mọi thứ khác chỉ để nạp prompt đó vào các công cụ [S1] [S3].

Ý lớn nhất: trước khi viết mã, đi một cái thang từ “có cần làm không” đến “viết mức tối thiểu chạy được”, dừng ở nấc đầu tiên đủ dùng [S1] [S2]. Đồng thời không được cắt kiểm tra dữ liệu ở ranh giới tin cậy, xử lý lỗi, bảo mật và khả năng tiếp cận [S2].

Dự án tự đo trên 39 việc: số dòng mã giảm 53%, thời gian giảm 41%, chi phí giảm 26% so với không dùng gì [S4]. Phần “Phản biện” nêu những điều các con số này chưa chứng minh.

Mỗi khẳng định mang một trong ba nhãn. **Nguồn: repo** nghĩa là đọc trực tiếp từ một tệp ở commit `c018488` (14/12/2026, nhánh `main`). **Người viết đếm** là con số tính bằng lệnh trên bản đã tải. **Suy luận** là nhận định của người viết. Mọi mô tả hành vi là “đọc tệp, chưa chạy”.

## Hồ sơ nhanh

| Mục | Giá trị | Nhãn |
|---|---|---|
| Là gì | một prompt “lập trình viên lười” cùng 7 lệnh phụ và các hook nạp nó | Nguồn: repo [S1] |
| Phiên bản | 5.4.0; giấy phép MIT | Nguồn: repo [S9] [S18] |
| Tác giả | Dietrich Gebert | Nguồn: repo [S9] |
| Chạy trên | Claude Code, Codex, Cursor, Gemini, Copilot, OpenCode và nhiều công cụ khác; README ghi 20 | Nguồn: repo [S1] [S14] |
| Quy mô | 234 tệp; prompt chính khoảng 590 từ | Người viết đếm [S2] |
| Cần có | `node` trên PATH cho các hook | Nguồn: repo [S5] |
| Sao trên GitHub | 219.107 sao, 12.969 fork (24/12/2026) | GitHub [S19] |

## Cái thang trước khi viết mã

README vẽ bảy nấc; tệp chỉ dẫn gộp thư viện chuẩn và tính năng nền tảng thành một nên liệt kê sáu [S1] [S2]. Trợ lý dừng ở nấc đầu tiên giải quyết được trọn việc.

1. **Có cần tồn tại không?** Bỏ tính năng, tùy chọn và độ linh hoạt không ai hỏi, và nói rõ đã bỏ gì. Yêu cầu mơ hồ thì làm bản nhỏ nhất đáp ứng việc chính [S2].
2. **Trong mã đã có chưa?** Nếu có hàm, thành phần hay cách làm sẵn, dùng đúng như mã xung quanh đang dùng [S2].
3. **Thư viện chuẩn hoặc nền tảng làm được không?** Ví dụ trình duyệt đã có ô chọn ngày. Nhưng nếu dự án có thành phần riêng thì thành phần của dự án thắng [S2].
4. **Thư viện đã cài có làm được không?** Không bao giờ thêm thư viện mới chỉ để thay vài dòng [S2].
5. **Có viết được một dòng người đọc hiểu ngay không?** Dòng khó hiểu không được tính là ngắn [S2].
6. **Cuối cùng mới viết mức tối thiểu chạy được** [S2].

Thang này chạy sau khi đã hiểu việc: trước đó trợ lý phải đọc đoạn mã sẽ đụng tới và liệt kê mọi chỗ thay đổi phải đến, gồm nơi gọi, bài kiểm thử, cấu hình, phần xuất ra ngoài [S1] [S2]. Sửa lỗi thì tìm mọi nơi gọi hàm, rồi sửa một lần ở mã dùng chung [S2]. README kể ví dụ ô chọn ngày: không dùng Ponytail, trợ lý viết 335 dòng dựng cả lịch; dùng Ponytail 5, nó ghép thành phần `Input` sẵn có với ô ngày của trình duyệt trong 10 dòng [S1]. Đây là ví dụ do dự án chọn.

## Không bao giờ cắt, và ba mức độ

Tệp chỉ dẫn liệt kê thứ không được cắt: kiểm tra dữ liệu tại ranh giới tin cậy (chỗ dữ liệu từ ngoài đi vào), xử lý lỗi để không mất dữ liệu, bảo mật, khả năng tiếp cận, phần hiệu chỉnh phần cứng thật cần, và mọi thứ người dùng đã yêu cầu [S2].

Logic mới không tầm thường, gồm nhánh rẽ, vòng lặp, bộ phân tích dữ liệu, tiền hoặc bảo mật, phải để lại một bài kiểm thử nhỏ hoặc câu tự kiểm bằng `assert`; thay đổi vụn thì không cần [S2]. Đi đường tắt có giới hạn biết trước thì ghi chú `shortcut: <giới hạn>, <khi nào nâng cấp>` [S2]; lệnh `/ponytail-debt` gom các ghi chú đó thành danh sách nợ [S12].

Có ba mức: `lite` làm đúng thứ được giao và nêu một dòng về cách nhỏ hơn để bạn chọn; `full` là mặc định, áp toàn bộ quy tắc; `ultra` còn chất vấn cả yêu cầu, phản đối phần mà nhu cầu không biện minh được [S2]. `off` tắt hẳn [S1]. Câu trả lời luôn kết thúc bằng điều đã bỏ hoặc chưa kiểm và rủi ro [S2].

## Cài đặt và những gì chạy ngầm

Trên Claude Code dùng hai lệnh plugin ở mục “Thử lần đầu”. Trên Codex: `codex plugin marketplace add DietrichGebert/ponytail`, rồi `codex plugin add ponytail@ponytail`, sau đó mở `/hooks` để tin cậy hai hook và mở luồng mới [S1]. Công cụ khác có thể chép `AGENTS.md` vào dự án [S1] [S14]; những bản chỉ dùng tệp quy tắc không có các lệnh [S1].

Plugin không chỉ thêm chữ. Ba hook chạy tự động [S5]:

- **Lúc mở, tiếp tục, xóa hoặc nén phiên**: ghi một tệp cờ `.ponytail-active` trong thư mục cấu hình của Claude, chèn bộ quy tắc vào ngữ cảnh, và thêm “bản đồ mã”, tức danh sách hàm và lớp theo thư mục, dựng bằng biểu thức chính quy trong tối đa 3 giây; đặt `PONYTAIL_MAP=0` để tắt [S6] [S7].
- **Khi trợ lý phụ khởi động**: chèn cùng bộ quy tắc vào subagent; `PONYTAIL_SUBAGENT_MATCHER` giới hạn loại nào nhận [S8].
- **Mỗi khi bạn gửi tin**: theo dõi việc đổi mức [S5].

Lần đầu, hook mở phiên còn có thể chèn lời nhắc để trợ lý đề nghị thêm dòng `statusLine` vào `settings.json` của bạn, nhằm hiển thị huy hiệu trạng thái [S6]. Suy luận: đây là lời nhắc trợ lý chủ động đề nghị sửa tệp cấu hình, nên đọc kỹ trước khi đồng ý.

Trên Claude Code từ bản 2.1.290, plugin còn vẽ một dải thông tin phía trên khung nhập: chi phí, số token, thời gian, tỷ lệ tái dùng mã và trạng thái kiểm thử. `/ponytail band` để ẩn; dải không hiện trong VS Code, phiên đám mây hay `claude -p` [S1] [S17].

## Các lệnh, và từ việc đến PR

Ngoài `/ponytail` còn có các lệnh sau [S1]:

- **`/ponytail-review`**: xem xét diff như người bị gọi dậy khi hệ thống hỏng. Thứ tự ưu tiên là đúng, an toàn, chịu tải, có kiểm thử, nhanh, rồi mới gọn; nó đọc cả mã gọi đến đoạn đã đổi [S10].
- **`/ponytail-audit`**: soát toàn repo, xếp theo mức quan trọng [S16].
- **`/ponytail-debt`**: gom các ghi chú `shortcut:` [S12].
- **`/ponytail-gain`**: hiện bảng số đo đã công bố; lệnh này không bịa con số riêng cho repo của bạn vì không có bản “không viết” để so [S13].
- **`/ponytail-help`**: tra nhanh.

`/ponytail-task-to-pr` nhận một phiếu việc hoặc mô tả, nhắc lại kế hoạch và chờ bạn đồng ý (kế hoạch nêu rõ sẽ đẩy nhánh, mở PR, đăng nhận xét). Sau đó nó làm trong worktree và nhánh riêng, mở PR, rồi lặp tối đa 10 vòng xem xét, mỗi vòng một trợ lý mới không đọc lịch sử trò chuyện. Phát hiện bị bác được chuyển kèm lý do cho vòng sau. Nó không bao giờ gộp mã, và chỉ chạy khi bạn gọi đúng tên lệnh [S11] [S1]. Cần git, repo GitHub và `gh` đã đăng nhập [S11].

## Số đo của dự án

Phép đo ngày 07/10/2026 dùng Claude Code 2.1.288 với Opus 5.5, 39 việc, mỗi việc 5 lần cho ba cách: không chỉ dẫn, Ponytail bản cũ 4.13 và Ponytail 5, tổng 585 phiên. Công cụ chạy lệnh (Bash) bị tắt [S4].

| So với không dùng gì | Ponytail 5 |
|---|---|
| Số dòng mã | giảm 53% |
| Token đầu ra | giảm 45% |
| Chi phí | giảm 26% (trung bình 0,200 xuống 0,142 USD mỗi phiên) |
| Thời gian | giảm 41% |
| Số lượt | giảm 22% |

Về đúng và an toàn, chỉ 18 việc có kiểm tra ẩn chạy mã: không dùng gì đạt 86/90, Ponytail 5 đạt 87/90. Sáu việc bảo mật cũ thì cả ba cách đạt 30/30 [S4]. Tác giả ghi rõ: ít mã hơn không làm mất độ đúng hay an toàn, mà cũng không tăng thêm [S4].

Về kiểm thử: ở những việc cần test, Ponytail 5 để lại test trong 98% trường hợp so với 68% khi không dùng gì; test của trợ lý bắt được 66% lỗi cấy vào so với 46% [S4].

## An toàn và quyền riêng tư

Đọc tệp cho thấy các điểm sau.

- Hook là mã JavaScript chạy trên máy bạn mỗi phiên, với quyền của bạn. Nên đọc trước khi cài trên máy làm việc [S5] [S6].
- Bản đồ mã đưa tên hàm và lớp của dự án vào ngữ cảnh, tức cũng đến nhà cung cấp mô hình như mọi nội dung khác trong phiên. Đây là **suy luận** từ cách hook hoạt động [S7].
- Bảng công việc (`ledger`) bật sẵn, ghi tệp CSV vào `~/.config/ponytail/band/` sau mỗi lượt [S9].
- Webhook là tùy chọn: để trống thì không có gì rời máy. Nếu đặt địa chỉ, mỗi lượt gửi một dòng dữ liệu JSON; tên công việc chỉ gửi khi bật `sendNames`, mặc định tắt [S9].
- Gỡ cài: lệnh gỡ của công cụ chỉ xóa tệp plugin. Tệp cờ, tệp cấu hình, bản sao script statusline và dòng `statusLine` còn lại; hãy chạy `node scripts/uninstall.js` **trước** khi gỡ plugin [S14] [S15].

## Phản biện

- **“-45% token” chỉ là token đầu ra.** Ảnh đầu trang ghi “-45% tokens” [S1], còn bảng đo ghi “Output tokens” [S4]. Token đầu vào, thường chiếm phần lớn một phiên, không được nêu trong bảng này. Con số chi phí giảm 26% mới gần với hóa đơn.
- **Đo trong điều kiện không có shell.** Trợ lý không chạy được lệnh để tự gỡ lỗi [S4]. Phiên làm việc thật thì có, nên chênh lệch có thể khác.
- **Một công cụ, một mô hình, tác giả tự đo.** Kết quả là của Claude Code với Opus 5.5 [S4]. Không có bên độc lập trong tệp đã đọc.
- **“98% logic rủi ro có test” cần đọc đủ hàng.** Ở những ô đã có test, test của cách không chỉ dẫn bắt được 77% lỗi cấy, Ponytail 5 bắt 69% [S4]. Ponytail thắng ở chỗ viết test thường xuyên hơn, không phải ở chỗ mỗi bài test kỹ hơn. Ponytail 5 cũng để lại test ở 45% việc không cần, cao hơn 36% [S4].
- **Câu trả lời ngắn không hẳn được thích hơn.** Trong phép chấm mù, so với không dùng gì, người chấm (một mô hình AI) chọn 82 lần cho Ponytail 5 và 106 lần cho cách không chỉ dẫn; dự án nói khác biệt không có ý nghĩa thống kê [S4]. README chỉ nhắc kết quả thắng bản cũ 110 so với 67 [S1].
- **Số về review chưa thấy phép đo.** README ghi review tìm ra 100% lỗi cấy so với 87% [S1]; người viết không tìm thấy số này trong các tệp kết quả của repo (người viết đếm, tìm bằng lệnh).
- **Đây là chữ, không phải rào chặn.** Quy tắc nói đừng cắt bảo mật, nhưng không có gì cưỡng chế ngoài việc trợ lý làm theo (suy luận) [S2].

## Điều cần nhớ

1. Ponytail là một prompt ngắn, được hook và plugin nạp vào trợ lý mỗi phiên [S1] [S5].
2. Đi thang từ “có cần không” đến “viết mức tối thiểu”, nhưng sau khi đã đọc và hiểu mã [S2].
3. Không cắt kiểm tra dữ liệu, xử lý lỗi, bảo mật, khả năng tiếp cận [S2].
4. Số đo giảm mã và chi phí là của dự án; độ đúng ngang nhau, không cao hơn [S4].
5. Đọc hook trước khi cài, và chạy script gỡ trước khi gỡ plugin [S6] [S15].

## Lưu ý

Người viết đọc tệp và chưa chạy bộ này; bài giúp hiểu repo, không phải khuyến nghị cài đặt. Bản clone ở commit `c018488`, nhánh `main`, ngày 14/12/2026. Số sao lấy ngày 24/12/2026 và đổi mỗi ngày [S19]. Phần mềm theo giấy phép MIT, không kèm bảo đảm [S18].

## Nguồn tham khảo

- [S1] [DietrichGebert/ponytail — README.md, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/README.md)
- [S2] [DietrichGebert/ponytail — skills/ponytail/SKILL.md, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail/SKILL.md)
- [S3] [DietrichGebert/ponytail — AGENTS.md, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/AGENTS.md)
- [S4] [DietrichGebert/ponytail — benchmarks/results/2026-10-07-agentic.md, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/benchmarks/results/2026-10-07-agentic.md)
- [S5] [DietrichGebert/ponytail — hooks/claude-codex-hooks.json, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/hooks/claude-codex-hooks.json)
- [S6] [DietrichGebert/ponytail — hooks/ponytail-activate.js, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/hooks/ponytail-activate.js)
- [S7] [DietrichGebert/ponytail — hooks/ponytail-map.js, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/hooks/ponytail-map.js)
- [S8] [DietrichGebert/ponytail — hooks/ponytail-subagent.js, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/hooks/ponytail-subagent.js)
- [S9] [DietrichGebert/ponytail — .claude-plugin/plugin.json, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/.claude-plugin/plugin.json)
- [S10] [DietrichGebert/ponytail — skills/ponytail-review/SKILL.md, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail-review/SKILL.md)
- [S11] [DietrichGebert/ponytail — skills/ponytail-task-to-pr/SKILL.md, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail-task-to-pr/SKILL.md)
- [S12] [DietrichGebert/ponytail — skills/ponytail-debt/SKILL.md, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail-debt/SKILL.md)
- [S13] [DietrichGebert/ponytail — skills/ponytail-gain/SKILL.md, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail-gain/SKILL.md)
- [S14] [DietrichGebert/ponytail — INSTALL.md, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/INSTALL.md)
- [S15] [DietrichGebert/ponytail — scripts/uninstall.js, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/scripts/uninstall.js)
- [S16] [DietrichGebert/ponytail — skills/ponytail-audit/SKILL.md, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail-audit/SKILL.md)
- [S17] [DietrichGebert/ponytail — hooks/claude-band.json, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/hooks/claude-band.json)
- [S18] [DietrichGebert/ponytail — LICENSE, 2026](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/LICENSE)
- [S19] [DietrichGebert/ponytail — GitHub API (219.107 sao, 12.969 fork ngày 24/12/2026), 2026](https://github.com/DietrichGebert/ponytail)
