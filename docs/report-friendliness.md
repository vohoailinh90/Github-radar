# Report có thân thiện với người dùng phổ thông không (2026-12-23)

Do agent `document-expert-ai` (`.claude/agents/document-expert-ai.md`) chấm 23 report trong `docs/reports/`. Điểm là nhận định của mô hình,
chia cho 4 lượt chạy nên thang giữa các nhóm có thể lệch. Không kiểm sự kiện với nguồn ngoài. Năm bài "(mới)" do cùng trợ lý viết ra phiên này,
và sau khi chấm đã được sửa vài lỗi (chi phí trợ lý AI, tên nền tảng, ví dụ phụ đề); điểm là của bản trước khi sửa.

Trung bình: thân thiện 2.7, mạch lạc 3.5, hiệu quả học 3.2 (trên 5).

## Kết luận

- Chia hai nhóm rõ: bài có "Kết luận ngắn, độ khó, cách bắt đầu, phù hợp hay không" đọc được; bài viết như khảo sát mã (superpowers,
  mattpocock-skills, gitnexus, archify, firecrawl, replica-skill) không thân thiện với người phổ thông.
- Người đọc hiểu công cụ để làm gì; yếu nhất là **bước đầu tiên**: không biết mở Terminal ra sao, thấy gì là thành công, gỡ thế nào.
- **Chi phí thật** thường thiếu: công cụ miễn phí nhưng trợ lý AI đi kèm có thể tính phí.
- Thuật ngữ đặt sau chỗ dùng; số commit, cách đếm, tên tệp chen vào mạch chính.

## Nên sửa trước

1. Thêm một trang đầu bằng lời thường cho 6 bài kỹ thuật kể trên.
2. Mọi bài: chi phí cả hệ (công cụ và trợ lý AI), dấu hiệu "đã thành công", cách gỡ.
3. Đưa thuật ngữ lên trước; chuyển số đếm, commit xuống cuối.

## Bảng điểm (thấp trước)

| Report | Thân thiện | Mạch lạc | Hiệu quả học |
|---|---|---|---|
| archify | 1 | 3 | 2 |
| firecrawl | 1 | 3 | 2 |
| gitnexus | 1 | 3 | 2 |
| mattpocock-skills | 1 | 3 | 2 |
| superpowers | 1 | 3 | 2 |
| replica-skill | 1 | 3 | 3 |
| graphify | 2 | 3 | 3 |
| andrej-karpathy-skills | 2 | 4 | 3 |
| build-your-own-x | 3 | 3 | 3 |
| rea | 3 | 3 | 3 |
| top30-claude-plugins | 2 | 4 | 3 |
| genai-agents | 2 | 4 | 4 |
| github-top3 | 3 | 3 | 4 |
| mdldm-maitian (mới) | 4 | 3 | 3 |
| awesome-handbook | 3 | 4 | 4 |
| ecc | 4 | 4 | 3 |
| jeecgboot (mới) | 3 | 4 | 4 |
| paperclip (mới) | 4 | 4 | 3 |
| agent-reach | 4 | 4 | 4 |
| concat (mới) | 4 | 4 | 4 |
| founder-skill (mới) | 4 | 4 | 4 |
| impeccable | 4 | 4 | 4 |
| ui-ux-pro-max-skill | 4 | 4 | 4 |

## Chi tiết

### archify
Điểm: thân thiện 1/5 · mạch lạc 3/5 · hiệu quả học 2/5

- Thân thiện: "nhận một bản mô tả hệ thống dạng JSON có kiểu (typed JSON IR)" ở ngay đoạn đầu; bài rất dài, không có bảng thuật ngữ.
- Mạch lạc: có ba tầng rõ, nhưng phần "Bắt đầu nhanh" cài bằng `npx` rồi bảo `cd archify` mà chưa nói thư mục đó lấy ở đâu.
- Học: "**(10 phút) Phá một tệp ví dụ.**" là bài của người biết lập trình.

Câu hỏi:
- Nó giải quyết gì? Một phần.
- Tôi có nên dùng không? Trả lời được, nhưng ở gần cuối.
- Làm bước đầu thế nào? Một phần (Node.js không nằm trong các bước).

Sửa:
1. Thêm trang đầu bằng lời thường: là gì, cho ai, phí (kể cả phí trợ lý AI), độ khó, nên hay không.
2. Đưa số đếm mã, CI, benchmark, "Người viết đã chạy gì" xuống phụ lục.
3. Viết "Bắt đầu" thành các bước liền mạch, có Node.js và một câu mẫu để gõ.

### ecc
Điểm: thân thiện 4/5 · mạch lạc 4/5 · hiệu quả học 3/5

- Thân thiện: "Độ khó: **Trung bình**" và giá rõ ngay đầu; nhưng "hook", "plugin", "ngữ cảnh" dùng trước, bảng thuật ngữ nằm cuối.
- Mạch lạc: đi từ vấn đề đến cài và lộ trình; số "71… 314… 98" lặp ba lần.
- Học: "Chạy `npx ecc-universal@2.2.3 setup`" không nói gõ ở đâu.

Câu hỏi:
- Nó giải quyết gì? Được.
- Tôi có nên dùng không? Được, trừ tổng chi phí (không nói phí Claude Code).
- Làm bước đầu thế nào? Một phần.

Sửa:
1. Đưa thuật ngữ lên trước, giải thích thêm Terminal, npx, plugin.
2. Thêm cách mở Terminal, một câu `/ecc:plan` mẫu, kết quả mong đợi, cách gỡ.
3. Ghi rõ chi phí trợ lý AI đi kèm.

### github-top3
Điểm: thân thiện 3/5 · mạch lạc 3/5 · hiệu quả học 4/5

- Thân thiện: "API là cách chương trình yêu cầu dữ liệu" giải thích tốt; nhưng đoạn văn dài, màn hình đầu không nói phí, độ khó.
- Mạch lạc: còn dấu vết slide ("**555.699 sao.** sao ·", "Slide này chỉ xác nhận"); mục 3 về việc kiểm tra chen trước nội dung.
- Học: "Trả lời được ba câu này" cho người đọc cách tự kiểm.

Câu hỏi:
- Ba kho giải quyết gì? Được.
- Tôi nên mở kho nào? Được.
- Làm bước đầu thế nào? Một phần: đường dẫn ba kho chỉ nằm ở "Nguồn", dạng địa chỉ dài.

Sửa:
1. Đầu bài thêm: cho ai, phí, độ khó, ba đường dẫn bấm được.
2. Dọn chữ lặp và chữ "slide"; chuyển mục 3 xuống cuối.
3. Rút gọn các đoạn dài, bớt lặp "đề xuất của người viết".

### graphify
Điểm: thân thiện 2/5 · mạch lạc 3/5 · hiệu quả học 3/5

- Thân thiện: "cây cú pháp tree-sitter, tất định" ngay đoạn đầu; "token", "MCP", "hook" không được giải thích.
- Mạch lạc: "hai bản phát hành trong hai ngày" lệch với "ba bản trong bốn ngày"; "truy vấn không cần trợ lý" nhưng lệnh mẫu bắt đầu bằng `/graphify`, kiểu gõ trong trợ lý.
- Học: "Nên thử nếu bạn làm việc với repo vừa và lớn" là lời khuyên rõ.

Câu hỏi:
- Nó giải quyết gì? Được.
- Tôi có nên dùng không? Được, nhưng ở cuối.
- Làm bước đầu thế nào? Một phần (`uv`, `pipx`, Python không hướng dẫn).

Sửa:
1. Đưa "nên hay không", phí, độ khó lên đầu, bằng lời thường.
2. Bỏ ghi chú nội bộ ("team VPS", "container", "SSH") khỏi bài đọc.
3. Thêm bảng thuật ngữ; chuyển mã nguồn, CI, số dòng xuống phụ lục.

### paperclip
Điểm: thân thiện 4/5 · mạch lạc 4/5 · hiệu quả học 3/5

- Thân thiện: "Nên thử nếu bạn **đã chạy vài trợ lý cùng lúc**" nói ngay đối tượng; thuật ngữ đặt trước.
- Mạch lạc: ngắn, một mạch; vấn đề chỉ gói trong chữ "bị rối".
- Học: "tắt bằng `telemetry.enabled: false` trong tệp cấu hình" không nói tệp nào; "tailnet", "loopback" khó hiểu.

Câu hỏi:
- Nó giải quyết gì? Được.
- Tôi có nên dùng không? Được, nhưng không có mức chi phí để hình dung.
- Làm bước đầu thế nào? Một phần: dừng ở "tạo trợ lý đầu tiên", chưa có việc mẫu.

Sửa:
1. Thêm một việc đầu tiên mẫu, dấu hiệu thành công, cách dừng và gỡ.
2. Chỉ rõ cách mở Terminal, cách đặt ngân sách, tệp cấu hình ở đâu.
3. Chuyển tuỳ chọn mạng nội bộ xuống phần nâng cao.

### agent-reach
Điểm: thân thiện 4/5 · mạch lạc 4/5 · hiệu quả học 4/5

- Thân thiện: “Độ khó: **Trung bình**” rõ ngay đầu; chưa nói trợ lý AI có tốn tiền không.
- Mạch lạc: “5 mặc định (…), 6 tùy chọn” giải thích muộn rằng Reddit ở tiêu đề không nằm trong nhóm mặc định.
- Học: “Dán cho trợ lý câu ‘Giúp tôi cài Agent Reach’” làm theo được.

Câu hỏi: giải quyết gì (đã); có nên dùng (một phần: thiếu chi phí trợ lý); bước đầu (một phần: đường dẫn `install.md` không hiện ở bước 2).

Sửa:
1. Nói ngay đầu: công cụ miễn phí, trợ lý AI và khóa giọng nói có thể mất phí.
2. Đặt đường dẫn cần dán ngay trong bước 2.
3. Đưa thuật ngữ lên trước; giải thích `uv`, PyPI; bỏ “CLI” vì thân bài không dùng.

### concat
Điểm: thân thiện 4/5 · mạch lạc 4/5 · hiệu quả học 4/5

- Thân thiện: “Độ khó: **Dễ**”, nhưng máy Mac có thể phải gõ lệnh trong Terminal.
- Mạch lạc: “macOS không mở được…” nằm rời sau bước 3, trong khi là việc của bước 2.
- Học: “giữ bản gốc của video” là lời khuyên dùng ngay được.

Câu hỏi: giải quyết gì (đã); có nên dùng (một phần: cấu hình máy, tiếng Việt chưa rõ); bước đầu (đã với Windows, một phần với Mac/Android).

Sửa:
1. Gộp lệnh Mac vào bước 2, giải thích cách mở Terminal, lặp lại cảnh báo chỉ dùng bản chính thức.
2. Ví dụ “tạo phụ đề tiếng Việt” cần nguồn hoặc ghi “chưa kiểm tiếng Việt”.
3. Viết lại câu AGPL/doanh thu bằng lời thường.

### founder-skill
Điểm: thân thiện 4/5 · mạch lạc 4/5 · hiệu quả học 4/5

- Thân thiện: “Nên thử nếu bạn **đang có một ý tưởng cụ thể**” rất rõ; không nói Claude tốn bao nhiêu.
- Mạch lạc: tiêu đề “11 ‘trợ lý’ Claude” lệch với “11 skill”, trong khi trợ lý phụ lên tới 100.
- Học: “coi tỉ lệ mua là mức trần” dạy đúng cách đọc kết quả.

Câu hỏi: giải quyết gì (đã); có nên dùng (một phần: chi phí, có dùng tiếng Việt được không); bước đầu (một phần: thiếu cách có Claude Code, Python).

Sửa:
1. Đổi tiêu đề thành “11 bộ hướng dẫn”.
2. Nói rõ cần gói/tài khoản nào; “Dễ” chỉ khi đã cài sẵn.
3. Bỏ “Thẻ phiên bản 0” và câu “phiên bản và trạng thái” không khớp bảng.

### mattpocock-skills
Điểm: thân thiện 1/5 · mạch lạc 3/5 · hiệu quả học 2/5

- Thân thiện: “TDD ở các ‘seam’ đã thỏa thuận” xuất hiện ngay Tóm tắt, chưa giải thích.
- Mạch lạc: “Bài đọc repo theo ba tầng” có khung, nhưng sau đó là chuỗi mô tả từng skill.
- Học: “Cài xong, bạn chạy `/setup-matt-pocock-skills`” mà không chỉ cách cài.

Câu hỏi: giải quyết gì (một phần); tôi có nên dùng (chưa: không có đối tượng, chi phí, độ khó); bước đầu (chưa).

Sửa:
1. Thêm “Kết luận ngắn”: dành cho lập trình viên, người thường có thể bỏ qua; độ khó, chi phí.
2. Thêm “Cách bắt đầu” có lệnh cài và một việc thử.
3. Chuyển số đếm, nhãn nguồn, chi tiết “Phản biện” xuống phụ lục.

### superpowers
Điểm: thân thiện 1/5 · mạch lạc 3/5 · hiệu quả học 2/5

- Thân thiện: “một hook chạy lúc mở phiên… 16 môi trường agent” quá khó ở đoạn đầu.
- Mạch lạc: mục “Luật sắt” nói “Bốn skill”, phần kết chỉ “Ba luật sắt”; thứ tự worktree trong “Bảy bước” bị đính chính tận “Phản biện”.
- Học: “không báo xong khi chưa có bằng chứng” là bài học mang đi được.

Câu hỏi: giải quyết gì (một phần); tôi có nên dùng (chưa); bước đầu (chưa: không có lệnh cài).

Sửa:
1. Mở bằng ví dụ đời thường, đối tượng, chi phí, độ khó.
2. Thêm cách cài và thử một yêu cầu nhỏ.
3. Rút phần SDD; giải thích “harness”, “nén ngữ cảnh”, “worktree” ngay lần đầu.

### awesome-handbook
Điểm: thân thiện 3/5 · mạch lạc 4/5 · hiệu quả học 4/5

- Thân thiện: “Phần cốt lõi cần trình duyệt và nơi ghi chú” dễ tiếp cận; nhưng “Awesome là gì” chỉ đến sau bảng 27 nhóm.
- Mạch lạc: tám chương đi từ dùng đến duy trì; “Bộ khung dưới đây” lại không có gì bên dưới.
- Học: mỗi bài có “Đầu ra cần đạt”.

Câu hỏi: giải quyết gì (đã); tôi có nên học (một phần: ai, bao lâu, học tới đâu là đủ); bước đầu (đã).

Sửa:
1. Đầu bài: giải thích Awesome, ai cần học, phần nào đủ cho người chỉ muốn dùng (chương 1–3).
2. Đưa bảng 27 nhóm xuống Chương 2.
3. Bỏ ghi chú sản xuất, số trang, liên kết “Bài đọc trên GitHub Radar” trỏ về chính bài.

### build-your-own-x
Điểm: thân thiện 3/5 · mạch lạc 3/5 · hiệu quả học 3/5

- Thân thiện: dòng đầu đã là chuyện hậu trường: “README được ghim commit”. Không nói giá hay tutorial bằng tiếng gì.
- Mạch lạc: bảy trang chủ đề lặp một khuôn “Đầu ra gợi ý”.
- Học: ví dụ database bảo “Mở chương trình bằng ./db” nhưng không chỉ cách tạo ra nó.

Câu hỏi: Repo giải quyết gì? **Trả lời được.** Tôi có nên dùng? **Một phần** (thiếu thời gian, ngôn ngữ đọc). Bước đầu? **Một phần**.

Sửa:
1. Mở đầu bằng: dành cho ai, cần biết lập trình, chi phí, tiếng của tài liệu.
2. Đưa “Chọn bài đầu tiên” và lộ trình lên trước hai bảng 31 nhóm.
3. Gộp bảy trang chủ đề; giải thích REPL, clone, container.

### gitnexus
Điểm: thân thiện 1/5 · mạch lạc 3/5 · hiệu quả học 2/5

- Thân thiện: “pipeline 20 phase, phân giải lời gọi cho 18 ngôn ngữ, lược đồ đồ thị” ngay màn hình đầu; MCP, monorepo, DAG không được giải thích.
- Mạch lạc: đầu bài nói “kết quả luôn kèm độ tin cậy”, phần sau chỉ nêu `impact` và `context`. Cảnh báo giấy phép, `serve` lặp nhiều lần.
- Học: tên tệp và hằng số lấn át quyết định.

Câu hỏi: Giải quyết gì? **Trả lời được**, nếu biết lập trình. Tôi có nên dùng? **Một phần** (có giấy phép, thiếu độ khó, thời gian). Bước đầu? **Một phần** (có lệnh, không nói thấy gì là thành công).

Sửa:
1. Thêm “Kết luận ngắn” bằng lời thường: ai cần, miễn phí khi nào, độ khó.
2. Chuyển pipeline, lược đồ, số dòng mã xuống phụ lục.
3. Đưa “Nên thử thế nào” lên sớm, kèm bảng thuật ngữ.

### impeccable
Điểm: thân thiện 4/5 · mạch lạc 4/5 · hiệu quả học 4/5

- Thân thiện: tốt, nhưng “rủi ro lớn nhất là hook tự chạy (xem dưới)” dùng “hook” trước khi giải nghĩa ở cuối bài.
- Mạch lạc: một mạch rõ; “62 quy tắc”, “24 lệnh” lặp lại.
- Học: ba tình huống giúp hình dung, chưa có ví dụ kết quả `critique`.

Câu hỏi: Giải quyết gì? **Trả lời được.** Tôi có nên dùng? **Một phần** (không nói trợ lý AI có thể tốn phí). Bước đầu? **Trả lời được.**

Sửa:
1. Đưa “Thuật ngữ” lên đầu; thêm P0–P3, terminal.
2. Nói rõ kỹ năng miễn phí nhưng công cụ AI đi kèm thì sao.
3. Thêm một ví dụ trước/sau bằng chữ.

### mdldm-maitian
Điểm: thân thiện 4/5 · mạch lạc 3/5 · hiệu quả học 3/5

- Thân thiện: “Nếu chỉ đăng YouTube thì không đáng công cài” rất rõ.
- Mạch lạc: “Bốn nền tảng Trung Quốc” nhưng chỉ nêu ba tên. “người bấm đăng” được kể là biện pháp giảm rủi ro, trong khi YouTube, X, Instagram “tự gửi”.
- Học: các bước dừng ở `doctor`, chưa tới lần đăng đầu.

Câu hỏi: Giải quyết gì? **Trả lời được.** Tôi có nên dùng? **Một phần**. Bước đầu? **Một phần**.

Sửa:
1. “Cần chuẩn bị” phải có trợ lý AI và chi phí của nó.
2. Thêm bước đưa video vào, gọi “整理发布”, kiểm tra, đăng; kèm thời gian.
3. Nói rõ nền tảng nào tự đăng và nền tảng thứ tư là gì.

### rea
Điểm: thân thiện 3/5 · mạch lạc 3/5 · hiệu quả học 3/5

- Thân thiện: ẩn dụ “bản vẽ” hay, nhưng Hopper, Ghidra, IDA không được giải nghĩa hay nói giá.
- Mạch lạc: khuyên thử “trên sản phẩm của chính bạn”, nhưng ví dụ đầu là “ứng dụng Notes” của người khác. “bốn repo còn lại trong loạt này” khó hiểu khi đọc lẻ.
- Học: không cho biết kết quả trông thế nào.

Câu hỏi: Giải quyết gì? **Trả lời được.** Tôi có nên dùng? **Trả lời được** (cần kỹ thuật, lưu ý pháp lý). Bước đầu? **Một phần** (“thư mục an toàn” là gì?).

Sửa:
1. Đổi ví dụ sang ứng dụng của chính bạn.
2. Thêm một mẫu câu trả lời kèm bằng chứng.
3. Rút đoạn fork/sao còn hai câu, bỏ so sánh với “loạt này”.

### top30-claude-plugins
Điểm: thân thiện 2/5 · mạch lạc 4/5 · hiệu quả học 3/5

- Thân thiện: “skill”, “plugin”, “coding agent”, “MCP” không được định nghĩa; đoạn văn đặc số sao, byte, số file.
- Mạch lạc: năm nhóm rõ ràng; cảnh báo lặp ở tóm tắt, hai phần giữa và “Điều cần nhớ”.
- Học: biết nhiều tên, khó nhớ và so sánh.

Câu hỏi: 30 repo này là gì? **Trả lời được.** Tôi nên chọn cái nào? **Một phần** (gợi ý ba repo phục vụ hiểu cách skill hoạt động). Cài thử thế nào? **Một phần** (không nói cần có gì, tốn gì).

Sửa:
1. Thêm bảng một trang: tên, việc làm được, độ khó, chi phí, rủi ro.
2. Thêm thuật ngữ và “bạn cần có trước” ở đầu.
3. Bỏ số file, byte, phương pháp đối chiếu sao khỏi mạch chính.

### andrej-karpathy-skills
Điểm: thân thiện 2/5 · mạch lạc 4/5 · hiệu quả học 3/5

- Thân thiện: "một skill cho plugin Claude Code, và một quy tắc `.mdc` cho Cursor" (chưa giải thích; không nói bài dành cho ai).
- Mạch lạc: "Bốn nguyên tắc sau đây đáp lại từng lỗi đó", nhưng phần Phản biện lại đếm "bốn đường phát hành", lệch với "ba kiểu" ở đầu.
- Học: "Người viết không chạy các lệnh này."

Câu hỏi: Nó giải quyết gì? **Trả lời.** Tôi có nên dùng? **Một phần.** Bước đầu làm sao? **Một phần** (lệnh `curl` không được in đầy đủ, không nói gõ ở đâu).

Sửa:
1. Mở bằng 3 dòng: dành cho ai, miễn phí, độ khó; giải nghĩa agent, skill, plugin.
2. Thêm mục "Thử ngay" với bước chép được.
3. Đưa số từ, số byte, so sánh từng ký tự xuống Lưu ý.

### firecrawl
Điểm: thân thiện 1/5 · mạch lạc 3/5 · hiệu quả học 2/5

- Thân thiện: "`fire-engine` chỉ vào danh sách khi biến `FIRE_ENGINE_BETA_URL` có giá trị" (mã nằm trong mạch chính; "cào", "endpoint", "monorepo" không giải thích).
- Mạch lạc: "rồi `fetch`, `pdf`, `document` (xem mục sau)", trong khi danh sách engine nằm ở mục **trước**.
- Học: "lấy khóa API ở dịch vụ lưu trữ" (không nói miễn phí hay trả tiền).

Câu hỏi: Nó giải quyết gì? **Một phần.** Tôi có nên dùng? **Một phần** (nhiều rủi ro, không có kết luận). Bước đầu làm sao? **Không.**

Sửa:
1. Thêm "Kết luận ngắn": ví dụ đời thường, ai nên dùng, chi phí, độ khó.
2. Thêm cách thử đơn giản nhất.
3. Chuyển engine, điểm số, route, hàng đợi xuống phụ lục; giữ hai cảnh báo (giấy phép, `robots.txt`).

### genai-agents
Điểm: thân thiện 2/5 · mạch lạc 4/5 · hiệu quả học 4/5

- Thân thiện: "đọc prompt (prefill) chạy song song ... bộ nhớ đệm KV" (khó). Điểm tốt: "agent chỉ là một vòng lặp quanh một mô hình".
- Mạch lạc: "40 trên 57 hàng" và "40 trên 59 notebook" đứng liền nhau, dễ tưởng là một số.
- Học: "Bước một: đọc bài vòng lặp while".

Câu hỏi: Repo dạy gì? **Trả lời.** Tôi có nên dùng? **Trả lời**, nhưng yêu cầu "biết Python cơ bản" tới gần cuối mới nói. Mở và chạy bài đầu thế nào? **Một phần** (không chỉ cách cài Jupyter).

Sửa:
1. Đưa đối tượng, yêu cầu Python, chi phí khóa API, giấy phép phi thương mại lên màn hình đầu.
2. Giải nghĩa notebook, khóa API, framework; thêm các bước chạy bài đầu.
3. Rút phần router và chi phí đọc/viết còn ý chính.

### jeecgboot
Điểm: thân thiện 3/5 · mạch lạc 4/5 · hiệu quả học 4/5

- Thân thiện: "người không chuyên chỉ nên xem demo. Độ khó: **Khó**" (rất rõ); nhưng "Maven và pnpm là công cụ biên dịch" vẫn khó hiểu.
- Mạch lạc: đã khuyên xem demo, nhưng demo chỉ nằm sau bốn bước cài: "Muốn chỉ xem".
- Học: "Cài Git, Docker Desktop, Maven và pnpm trước" (không chỉ lấy ở đâu, mất bao lâu).

Câu hỏi: Nó giải quyết gì? **Trả lời.** Tôi có nên dùng? **Trả lời.** Bước đầu làm sao? **Một phần.**

Sửa:
1. Đưa "Xem thử, không cần cài" lên đầu mục, kèm cách vào và những gì nên bấm thử.
2. Ghi các bước cài là "dành cho đội kỹ thuật".
3. Giải nghĩa Java, Vue, SaaS, "cổng", sudo, Claude Code.

### replica-skill
Điểm: thân thiện 1/5 · mạch lạc 3/5 · hiệu quả học 3/5

- Thân thiện: "mọi handler idempotent" (không hiểu được).
- Mạch lạc: "mọi bước chạm vào nó" mâu thuẫn với bảng đọc/ghi: design, backend, test, brand, launch không ghi `features.csv` ở cột đọc hay ghi.
- Học: "dán một `SKILL.md` ở đầu cuộc trò chuyện" là cách thử dễ nhất nhưng nằm ở gần cuối.

Câu hỏi: Nó giải quyết gì? **Trả lời.** Tôi có nên dùng, tốn gì? **Một phần** (có phí tài khoản cửa hàng, không nói độ khó hay tổng chi phí). Bước đầu làm sao? **Một phần** (không có cách cài).

Sửa:
1. Thêm "Kết luận ngắn": ai làm được, cái gì miễn phí, cái gì trả tiền.
2. Thêm "Thử ngay": chạy riêng `replica-entrepreneur` trước.
3. Sửa câu "mọi bước"; rút chi tiết backend, DNS, công cụ Python.

### ui-ux-pro-max-skill
Điểm: thân thiện 4/5 · mạch lạc 4/5 · hiệu quả học 4/5

- Thân thiện: "mà không cần biết thiết kế" (rõ ngay).
- Mạch lạc: bước 1 chỉ yêu cầu trợ lý AI và Python, đến bước 4 mới dùng `npm install` mà chưa nhắc phải có Node.js/npm.
- Học: "Nhờ trợ lý “Làm trang web cho một spa”, rồi xem gợi ý."

Câu hỏi: Nó giải quyết gì? **Trả lời.** Tôi có nên dùng? **Trả lời** (giá Premium không rõ, bài đã nói thật). Bước đầu làm sao? **Một phần.**

Sửa:
1. Nói gõ lệnh ở đâu (ô chat Claude Code hay Terminal), tách hai đường cài, nêu npm.
2. Đưa "Thuật ngữ" lên trước "Cách bắt đầu"; thêm marketplace, Terminal.
3. Thêm một ví dụ kết quả trả về (nếu README có), bỏ "49 thẻ".
