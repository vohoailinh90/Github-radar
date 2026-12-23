# Đánh giá logic, mạch lạc và giá trị học được (2026-12-23)

Do agent `document-expert` (`.claude/agents/document-expert.md`) chấm: 18 report trong `docs/reports/` và 37 bài `vi.md` trong `digests/`.
Điểm là nhận định của mô hình, không phải phép đo; chia cho 7 lượt chạy nên thang giữa các nhóm có thể lệch nhau. Không kiểm sự kiện với
nguồn ngoài, không mở hình SVG. Điểm và chi tiết là của bản trước khi sửa; sau đó chỉ có lỗi 4 (thiếu mục nguồn) được sửa, các lỗi khác còn nguyên.

| Trung bình | Logic | Mạch lạc | Học được |
|---|---|---|---|
| 18 report | 3.6 | 3.6 | 3.1 |
| 37 digest | 3.2 | 3.4 | 3.0 |

## Người đọc phổ thông học được gì

Nắm được công cụ giải quyết việc gì và gồm những phần nào. Chỗ yếu nhất là **tự làm theo**: nhiều bài thiếu bước tải mã hoặc cài đặt,
và dùng thuật ngữ mà không giải thích.

## Lỗi lặp lại

1. **Chuỗi lệnh đứt:** thiếu `git clone`, cài công cụ, `cd`, đặt khóa API, hoặc dùng tệp, biến chưa tạo.
2. **Thuật ngữ không giải thích;** mục "Từ khóa" nằm cuối bài, ngắn, đôi khi định nghĩa từ không dùng tới.
3. **Lời hứa đầu bài không được đáp ứng** ("dùng thế nào" nhưng không có ví dụ).
4. **Report trích `[S1]`… nhưng không có mục nguồn** trong `report.md` (agent-reach, ecc, rea, impeccable, ui-ux-pro-max-skill).
5. **Trùng ý giữa các mục** và giọng "README nói / không ghi" làm loãng bài.

## Nên sửa trước

- Lỗi 4: **đã sửa** (mục `## Nguồn` từ `sources.json` trong 5 report).
- Lỗi 1 và 2: sửa prompt viết bài và renderer để các bài **mới** có bước chuẩn bị đủ và giải thích từ khó. Lệnh vẫn phải chép từ README,
  không nới `radar/gates.py`.
- Digest đã lưu là câu trả lời gốc của mô hình (`draft-*.json`); muốn sửa bài cũ phải viết lại từng repo theo yêu cầu của chủ repo.

## Bảng điểm report (thấp trước)

| Tài liệu | Logic | Mạch lạc | Học được |
|---|---|---|---|
| graphify | 3 | 3 | 2 |
| archify | 4 | 3 | 2 |
| firecrawl | 4 | 3 | 2 |
| gitnexus | 4 | 3 | 2 |
| replica-skill | 3 | 3 | 3 |
| superpowers | 3 | 3 | 3 |
| build-your-own-x | 4 | 3 | 3 |
| genai-agents | 3 | 4 | 3 |
| mattpocock-skills | 4 | 3 | 3 |
| rea | 3 | 4 | 3 |
| ui-ux-pro-max-skill | 3 | 4 | 3 |
| andrej-karpathy-skills | 3 | 4 | 4 |
| ecc | 4 | 4 | 3 |
| github-top3 | 4 | 3 | 4 |
| agent-reach | 4 | 5 | 3 |
| awesome-handbook | 4 | 4 | 4 |
| impeccable | 4 | 4 | 4 |
| top30-claude-plugins | 4 | 4 | 4 |

## Bảng điểm digest (thấp trước)

| Tài liệu | Logic | Mạch lạc | Học được |
|---|---|---|---|
| 2026-11-07/replica-skill | 2 | 2 | 2 |
| 2026-11-14/huginn | 2 | 2 | 2 |
| 2026-10-16/flowkit | 3 | 3 | 1 |
| 2026-10-17-5/supervision | 2 | 3 | 2 |
| 2026-10-17-7/agency-agents-zh | 2 | 3 | 2 |
| 2026-10-13-5/oh-my-claudecode | 3 | 3 | 2 |
| 2026-10-14/deepseek-harness | 3 | 3 | 2 |
| 2026-10-21/ecc | 3 | 3 | 2 |
| 2026-10-14/ant-design-pro | 4 | 3 | 2 |
| 2026-10-16-2/flowkit | 3 | 3 | 3 |
| 2026-10-16-4/impeccable | 4 | 2 | 3 |
| 2026-10-17-2/agent-orchestrator | 3 | 3 | 3 |
| 2026-10-17-3/oh-my-claudecode | 3 | 3 | 3 |
| 2026-10-17-5/chat-on-steroids | 3 | 3 | 3 |
| 2026-10-17-5/rea | 3 | 3 | 3 |
| 2026-10-17/orca | 3 | 3 | 3 |
| 2026-11-07/firecrawl | 2 | 4 | 3 |
| 2026-11-18/skill-recorder | 3 | 3 | 3 |
| 2026-10-12/agent-reach | 3 | 4 | 3 |
| 2026-10-13-4/ai-website-cloner-template | 3 | 4 | 3 |
| 2026-10-13/voicestudio | 3 | 4 | 3 |
| 2026-10-17-4/oh-my-claudecode | 3 | 3 | 4 |
| 2026-10-17-6/orca | 4 | 3 | 3 |
| 2026-10-28/peach | 3 | 4 | 3 |
| 2026-10-31/hermes-agent | 3 | 4 | 3 |
| 2026-11-14/esp32-iphone-agent | 3 | 4 | 3 |
| 2026-10-13-2/scrapling | 4 | 4 | 3 |
| 2026-10-13-3/playwright | 4 | 4 | 3 |
| 2026-10-16-3/pyvideotrans | 4 | 3 | 4 |
| 2026-10-16-3/vimax | 3 | 4 | 4 |
| 2026-10-16-3/wan2-2 | 3 | 4 | 4 |
| 2026-10-16-4/ui-ux-pro-max-skill | 4 | 3 | 4 |
| 2026-10-24/kestra | 4 | 4 | 3 |
| 2026-10-16-3/videolingo | 4 | 4 | 4 |
| 2026-10-16-4/playwright-mcp | 4 | 4 | 4 |
| 2026-10-16-3/moneyprinterturbo | 4 | 4 | 5 |
| 2026-10-24/opengym | 4 | 5 | 4 |

## Chi tiết report

### agent-reach
Điểm: logic 4/5 · mạch lạc 5/5 · học được 3/5

**Học được:** công cụ giúp trợ lý AI đọc 14 nền tảng, chỉ đọc; rủi ro tài khoản, gói giả, chi phí.
**Còn thiếu:** đường dẫn cài và kết quả mong đợi.

1. Cả bài: trích [S1]–[S5] nhưng không có mục nguồn. Sửa: in danh sách từ `sources.json`.
2. "Cách bắt đầu" bước 2: "kèm đường dẫn `install.md` ghi trong README". Người đọc không biết đường dẫn nào. Sửa: in URL (đã có ở S5).
3. "6 tùy chọn, 3 thử nghiệm": không nêu tên; tiêu đề hứa Reddit mà không nói Reddit có cần đăng nhập. Sửa: thêm bảng kênh theo ba nhóm.
4. Bước 5 "xem trạng thái Agent Reach": không nói thấy gì thì là thành công. Sửa: thêm một câu.

### archify
Điểm: logic 4/5 · mạch lạc 3/5 · học được 2/5

**Học được:** agent đặt bố cục, công cụ kiểm tra và vẽ; "hợp lệ" chưa chắc đúng, đẹp; đo được 8/15; giấy phép vừa đổi.
**Còn khó:** JSON IR, CLI, CI, DNS rebinding; hình dung một sơ đồ thật.

1. Cả bài (nhất là "Mã nguồn nằm ở đâu", "Dự án được làm như thế nào"): chi tiết cho người bảo trì ("CODEOWNERS", "zlib `1.3.1-e00f703`") che mạch chính. Sửa: chuyển xuống phụ lục.
2. Không có giải nghĩa thuật ngữ. Sửa: thêm bảng ngắn ở đầu.
3. "Bắt đầu nhanh": `cd archify` sau `npx skills add … -g`, không nói thư mục đó ở đâu. Sửa: thêm bước tải repo.
4. "bốn cổng… chỉ có bốn kiểm tra tệp… đủ chín kiểm tra": hai thứ "bốn" khác nhau dễ lẫn. Sửa: giải thích cổng và kiểm tra.
5. "Giấy phép": "trước chuyển đổi `25cf3708` (19/10/2026)" cạnh "mang ngày 25/10/2026". Người đọc không rõ đổi ngày nào; "hôm nay" cũng mơ hồ. Sửa: nói rõ quan hệ hai commit.

### github-top3
Điểm: logic 4/5 · mạch lạc 3/5 · học được 4/5

**Học được:** ba kho dùng cho ba nhu cầu; sao không phải chất lượng; đọc cột Auth/HTTPS/CORS; lộ trình 7 buổi.
**Còn thiếu:** địa chỉ ba repo ngay đầu bài.

1. Mục 2: "**555.699 sao.** sao ·" (lặp ở cả ba). Sửa renderer.
2. Mục 5, 11, 17: "Database · Git · Docker Hệ điều hành · Network stack Học cách…": dòng dính nhau. Sửa: tách ý.
3. Mục 11, 14: "Các tên nhóm lớn trong slide", "Slide này chỉ xác nhận": bài đọc nói như slide. Sửa: viết lại.
4. Hầu hết mục: đoạn văn lặp bảng/gạch đầu dòng và lời rào "ví dụ của người viết". Sửa: nêu một lần.
5. Nguồn [S7], [S8] (quy cách nội bộ) không được trích ở đâu. Sửa: bỏ.

### graphify
Điểm: logic 3/5 · mạch lạc 3/5 · học được 2/5

**Học được:** biến thư mục thành đồ thị để hỏi; cạnh đọc thẳng khác cạnh suy ra; số đo do dự án tự đo; "80%" thiếu bảng đo.
**Còn khó:** đồ thị/nút/cạnh, MCP, hook, recall@10, BM25, kappa; điều kiện cài `uv`.

1. "Dùng đồ thị": "truy vấn không cần trợ lý" nhưng lệnh là `/graphify query`, dạng gõ trong trợ lý. Sửa: thống nhất.
2. Tóm tắt "hai bản phát hành trong hai ngày" so với "ba bản liên tiếp ra ngày 23, 25 và 27/10". Sửa: dùng một cách nói.
3. "12 cạnh được kiểm tay": không nêu kết quả. Sửa: thêm số đúng hoặc bỏ.
4. "Đo hiệu quả": bảng không giải thích LOCOMO, recall đo gì, liên quan gì đến mã. Sửa: thêm câu đọc bảng.
5. "Lưu ý": "yêu cầu là để team VPS phản biện… trước khi dựng slide… `/srv/team`" là ghi chú nội bộ. Sửa: chỉ ghi "chưa có người độc lập duyệt".

### awesome-handbook
Điểm: logic 4/5 · mạch lạc 4/5 · học được 4/5
**Học được:** awesome là danh mục dẫn tới danh sách con; đặt yêu cầu và so sánh bằng bằng chứng; dựng, đóng góp, bảo trì một danh sách.
**Còn thiếu:** không có ví dụ đã điền của đầu ra (hồ sơ, bảng so sánh, entry) ngay trong bài.
1. D.77 và Bài 02: "theo hai tầng" nhưng tiêu đề "đúng ba tầng liên kết". Sửa: "hai lớp danh sách, rồi tài nguyên đích".
2. Giới hạn (d.652): "Bộ khung dưới đây", phía dưới không có bộ khung. Sửa: trỏ tới `lab/`.
3. Thuật ngữ dùng trước hoặc không giải thích: "Manifesto" (Bài 01, giới thiệu ở Chương 3), "commit", "fork", "badge". Sửa: giải nghĩa lần đầu.
4. Mỗi bài có link "Bài đọc trên GitHub Radar" trỏ về chính mục đó. Sửa: bỏ khi đang ở bản gốc.
5. Đầu bài: "một trang được Moda xuất dạng ảnh" là ghi chú sản xuất, "trang 7…" vô nghĩa khi đọc Markdown. Sửa: chỉ giữ ở bản PDF.

### impeccable
Điểm: logic 4/5 · mạch lạc 4/5 · học được 4/5
**Học được:** công cụ cho AI bộ lệnh thiết kế; năm bước thử; rủi ro hook, telemetry; khi nào chưa nên dùng.
**Còn khó:** người không chuyên không biết mở terminal ở đâu, kết quả `critique` trông thế nào.
1. [S1]–[S4] được trích khắp bài nhưng không có mục "Nguồn tham khảo". Sửa: thêm danh sách.
2. Hạn chế: "hook cài sẵn vẫn chạy cả khi bạn từ chối lệnh của AI" rất khó hiểu. Sửa: nêu ví dụ cụ thể.
3. "P0 đến P3", "npx", "CI", "engine", "telemetry": chỉ CI có trong Thuật ngữ. Sửa: bổ sung.
4. Audience là "người không chuyên", nhưng bước 2 chỉ ghi "Trong thư mục dự án chạy". Sửa: thêm một câu cách mở terminal và dấu hiệu thành công.

### mattpocock-skills
Điểm: logic 4/5 · mạch lạc 3/5 · học được 3/5
**Học được:** hỏi theo cây quyết định; từ điển chung; dòng grill → spec → ticket → code → review; gỡ lỗi bằng vòng phản hồi.
**Còn thiếu:** không cài và không dùng thử được.
1. Tóm tắt hỏi "dùng thế nào", viết "Cài xong" nhưng không có lệnh hay bước cài. Sửa: thêm mục "Bắt đầu".
2. "seam" (d.13, định nghĩa ở d.70), "ADR", "triage", "harness", "worktree" không giải thích kịp. Sửa: thêm bảng thuật ngữ.
3. Phản biện mở bằng "các tệp của chính repo không khớp nhau", nhưng mục 4–6 (khoảng trống, số tự nêu, độ dài) không phải lệch. Sửa: tách mục.
4. "Mọi thứ phải vào bản đồ" (d.82) nằm lạc dưới "Thiết kế sâu, triage"; "bản đồ" mang nhiều nghĩa. Sửa: chuyển về phần `ask-matt`.
5. Văn dày tên lệnh, không có ví dụ một phiên thật; `/retro`, `/handoff` chỉ được nêu tên. Sửa: một ví dụ xuyên suốt.

### superpowers
Điểm: logic 3/5 · mạch lạc 3/5 · học được 3/5
**Học được:** hook nạp skill mở đầu; bảy bước; ba "luật sắt"; vì sao cần sổ cái và giới hạn vòng sửa.
**Còn thiếu:** cách cài, cách tắt, một ví dụ phiên làm việc.
1. D.17 và d.136: "không có mã sản phẩm trước khi thiết kế được duyệt", nhưng d.38 cho việc rõ ràng "làm luôn". Sửa: nêu ngoại lệ ở cả ba chỗ.
2. Hứa "dùng thế nào", có "16 mục cài đặt" và "Cài xong" nhưng không có lệnh nào. Sửa: thêm mục cài.
3. Phản biện 5: "chỉ nói bộ skill thiết yếu 'không gì cần làm đặc biệt'" là câu vô nghĩa. Sửa: viết lại.
4. "Bốn skill chứa Iron Law" rồi chỉ kể ba và viết "Cả ba". Sửa: nói rõ `writing-skills` bàn ở dưới.
5. Phần subagent quá chi tiết; "harness", "SHA", "HEAD tách rời" không giải thích. Sửa: rút gọn, thêm thuật ngữ.

### build-your-own-x
Điểm: logic 4/5 · mạch lạc 3/5 · học được 3/5

**Học được:** repo là mục lục liên kết, không phải app; 31 nhóm; cách chọn bài nhỏ và tự kiểm tra mức hiểu.
**Còn thiếu:** kiến thức cơ chế của từng nhóm; cách chạy ví dụ database.

1. Nhiều mục (muc-08 đến muc-14) lặp một khuôn lời khuyên chung ("Đầu ra gợi ý", "kiểm tra điều kiện ở nguồn"), người đọc học ít. → Gộp thành một mục phương pháp, mỗi nhóm thêm một giải thích cụ thể.
2. muc-10, "Compiler và interpreter": "là hai thuật ngữ thường gặp" nhưng không nói khác nhau ra sao. → Định nghĩa mỗi từ một câu.
3. muc-15: "Mở chương trình bằng ./db" nhưng không nói cách biên dịch ra `db`. → Thêm bước đó nếu nguồn có, hoặc ghi rõ phải xem ở nguồn.
4. `REPL` có giải thích, còn `InputBuffer`, `getline()`, "browser engine", LLM, diffusion thì không. → Chú giải ngắn.
5. Mục lục ghi "trang 3…20", "Bản đồ hai trang sau": vô nghĩa khi đọc Markdown/HTML. → Bỏ số trang.

### ecc
Điểm: logic 4/5 · mạch lạc 4/5 · học được 3/5

**Học được:** ECC thêm quy trình lập kế hoạch → kiểm thử → duyệt; lệnh cài và thử; rủi ro hook, độ lớn.
**Còn khó:** dùng TDD bằng lệnh nào; cách gỡ cài.

1. Cả bài trích [S1]–[S4] nhưng không có mục nguồn. → Thêm danh sách kèm liên kết.
2. "Kết luận ngắn": "gói Pro trả phí chỉ cho repo riêng tư" dễ hiểu là repo riêng tư phải trả tiền. → "Pro là ứng dụng GitHub tùy chọn cho repo riêng tư" (như mục Hạn chế).
3. MCP, lint, build, repo không được giải nghĩa; hook, harness giải nghĩa rải rác hoặc cuối bài. Thân bài gọi "trợ lý con", thuật ngữ gọi "Agent con". → Thống nhất, giải nghĩa lần đầu.
4. Lộ trình "Ngày 3–4: bật quy trình kiểm thử (TDD)" không nói bật thế nào.
5. "Cách bắt đầu" không nói gõ lệnh ở đâu (terminal) và bước nào gõ trong Claude Code.

### rea
Điểm: logic 3/5 · mạch lạc 4/5 · học được 3/5

**Học được:** đảo ngược phần mềm là gì; REA trả kết quả kèm bằng chứng; rủi ro pháp lý, giả mạo.
**Còn khó:** kết quả trông ra sao; chi phí công cụ phân tích sâu.

1. Trích [S1]–[S5] nhưng không có mục nguồn; [S5] hoàn toàn không xác định được. → Thêm danh sách.
2. "Vì sao được đánh giá cao" dẫn 463 nghìn sao làm lý do, ngay sau đó "Cần dè dặt" nghi ngờ chính số này. → Đưa sao sang mục rủi ro.
3. "bốn repo còn lại trong loạt này": người đọc không biết loạt nào. → Nêu tên loạt hoặc viết "bốn repo so sánh".
4. "Kiểm tra trước khi phát hành" dùng `rea audit-release-exposure`, nhưng phần cài chỉ có `npx rea-agents setup`; không rõ lệnh `rea` có từ đâu.
5. "Miễn phí" nhưng không nói Hopper, Ghidra, IDA, Kuna có tốn tiền hay không; các tên này không được giải thích.

### gitnexus
Điểm: logic 4/5 · mạch lạc 3/5 · học được 2/5

**Học được:** đồ thị tính sẵn giúp agent biết "ai gọi hàm này"; cấm dùng thương mại nếu không có giấy phép riêng; đừng mở `serve` ra mạng khi chưa có token.
**Còn khó:** hầu hết phần cơ chế.

1. DAG, symbol, MCP, tree-sitter, taint, PDG, RRF, BM25, MRO không được giải nghĩa. → Thêm ví dụ một câu hỏi và kết quả, cùng bảng thuật ngữ.
2. Phần giữa là liệt kê tên phase, node, công cụ; mạch "dùng để làm gì" bị mất. → Chuyển xuống phụ lục.
3. "Lưu ý" đoạn 2 kể lịch sử sửa file, canvas, PDF, PPTX: không liên quan người đọc. → Bỏ.
4. Mục bảo mật: "từ chối khởi động khi đặt GITNEXUS_PUBLIC_ORIGIN" và `GITNEXUS_MCP_AUTH_TOKEN` cạnh "chưa tự xác thực" gây rối. → Nói rõ token bảo vệ phần nào.
5. Tóm tắt có "Ba ý đáng mang theo", cuối bài "Bốn điều", nội dung lặp. → Giữ một danh sách.

### top30-claude-plugins
Điểm: logic 4/5 · mạch lạc 4/5 · học được 4/5

**Học được:** mỗi repo làm gì; bốn cách cài và rủi ro; "free" không có nghĩa không tốn gì; nên đọc repo nào trước.
**Còn khó:** skill, plugin, MCP khác nhau thế nào.

1. Không định nghĩa skill, plugin, marketplace, MCP, TDD, YAGNI, DRY, telemetry. → Thêm bảng thuật ngữ đầu bài.
2. "Chọn ba repo", mục Ba: "đó là điều Matt Pocock phê bình ở các khung 'sở hữu quy trình'". Phần Matt Pocock chỉ nêu GSD, BMAD, Spec-Kit, không nêu Superpowers. → Bỏ hoặc ghi là suy luận.
3. Diagram Design: "xem phần Lưu ý", nhưng Lưu ý không nói gì về giấy phép repo này. → Ghi thẳng tên giấy phép.
4. Ba mươi đoạn dày đặc, không có bảng tổng hợp. → Thêm bảng: repo, việc làm, cách cài, cảnh báo.
5. Đầu nhóm 3: "Ba repo giảm token (… Claude-Mem)", nhưng đoạn Claude-Mem chỉ nói lưu ngữ cảnh, không nói giảm token.

### andrej-karpathy-skills
Điểm: logic 3/5 · mạch lạc 4/5 · học được 4/5

**Học được:** bốn nguyên tắc; lỗi mỗi nguyên tắc chữa; chưa có số đo hiệu quả.
**Còn thiếu:** địa chỉ để chạy `curl`.

1. D.17, 87: "Mỗi nguyên tắc có một phép thử", nhưng mục "Bốn nguyên tắc" chỉ nêu phép thử cho số 2 và 3. Sửa: "hai nguyên tắc", hoặc bổ sung.
2. D.13 "hai cách cài đặt", nhưng mục "Cài đặt" có ba (plugin, `CLAUDE.md`, Cursor). Sửa: "ba".
3. D.67: "tải về bằng `curl -o CLAUDE.md` từ địa chỉ raw" không làm theo được. Ghi lệnh đầy đủ.
4. D.11–17, 65: "agent", "skill", "plugin", "diff" không giải thích. Thêm bảng thuật ngữ.

### firecrawl
Điểm: logic 4/5 · mạch lạc 3/5 · học được 2/5

**Học được:** Firecrawl lấy nội dung web cho AI; bản tự chạy mặc định không xác thực; phần chống bot nằm ngoài repo; nhiều giấy phép.
**Còn thiếu:** cách gọi thử, cách tự cài, khi nào nên dùng.

1. D.11 hứa "dùng thế nào" nhưng không có lệnh hay ví dụ gọi nào. Thêm mục "Thử trong 5 phút".
2. D.56–61, 104: nhiều tên biến, điểm, trọng số; không nói điểm chất lượng và ngưỡng "một nửa" phối hợp thế nào. Thay bằng một ví dụ (một URL PDF).
3. D.97: tiêu đề "cách cài khác nhau cho từng nơi", thân bài chỉ cho thấy phát triển và tự lưu trữ là hai đường. Đổi tiêu đề: "Dễ nhầm hai tệp `.env`".
4. "monorepo", "worker", "route", "SIEM", "submodule" không giải thích.
5. D.96 (`CLAUDE.md` lệch `AGENTS.md`) lạc khỏi mạch. Bỏ.

### genai-agents
Điểm: logic 3/5 · mạch lạc 4/5 · học được 3/5

**Học được:** agent là vòng lặp; luật bắt buộc phải nằm trong mã; nên đọc bài nào trước; chỉ dùng phi thương mại.
**Còn thiếu:** cách tải repo, cài Jupyter và mở notebook đầu tiên.

1. D.29: `Hr_AI_Agent.ipynb` "không được liên kết trong README", nhưng D.35 và D.41 nói README có "trợ lý nhân sự". Làm rõ có phải cùng một bài; kiểm lại phép cộng 56+2+1.
2. D.137 "Chạy thế nào" chỉ có `.env` và chạy ô. Thêm các bước từ số không.
3. D.121–127: "token", "ECE", "temperature scaling", "prefill", "bộ nhớ đệm KV" khó hiểu. Giải thích hoặc lược.
4. D.155: yêu cầu "Python cơ bản" đến cuối mới nói. Đưa lên Tóm tắt.
5. D.41: "năm trong bảy bài (số 53 đến 57) xoay quanh phê duyệt, đo lường và chi phí", gồm cả bài vòng lặp while. Nói rõ liên hệ hoặc sửa số.

### replica-skill
Điểm: logic 3/5 · mạch lạc 3/5 · học được 3/5

**Học được:** chuỗi 11 bước; giới hạn pháp lý; "miễn phí" không gồm dịch vụ; cách lọc đánh giá người dùng.
**Còn thiếu:** cách cài và câu lệnh bắt đầu.

1. Không có mục cài đặt dù D.11 hỏi "dùng thế nào". Thêm lệnh cài và một câu yêu cầu mẫu.
2. D.73 (bước `diff`): "tốt hơn bản gốc" cần bản sửa từ `entrepreneur`, là bước sau (D.48). Nói rõ phải quay lại `build`, rồi `diff`.
3. D.122: "trade dress mà `design` nhắc tới" chưa từng xuất hiện hay được giải nghĩa. Định nghĩa ở D.63.
4. D.117: "tên hàm test là \"reel copy\"... chữ cho video ngắn" là suy đoán khó hiểu. Bỏ.
5. D.69–105 dày thuật ngữ ("idempotent", "webhook", "SPF, DKIM, DMARC") và chi tiết mã. Rút gọn.

### ui-ux-pro-max-skill
Điểm: logic 3/5 · mạch lạc 4/5 · học được 3/5

**Học được:** công cụ gợi ý giao diện theo ngành; khi nào nên dùng; gợi ý vẫn cần người duyệt.
**Còn thiếu:** kết quả trông ra sao; cách mở nơi gõ lệnh.

1. Bài trích [S1]–[S4] nhưng không có mục nguồn. Thêm "Nguồn tham khảo".
2. D.55 chỉ yêu cầu Python, D.58 lại dùng `npm`. Ghi thêm Node.js/npm.
3. D.56–58 đánh số như các bước nối tiếp dù là hai đường thay thế. Tách "Cách A: Claude Code", "Cách B: công cụ khác".
4. D.37–39: "Vì sao được đánh giá cao" chỉ có số sao và số tính năng, không chứng minh lý do. Đổi thành "Quy mô".
5. D.25, 40: "49 thẻ", "80 kiểu... (51 đang dùng)" khó hiểu. Giải thích hoặc bỏ.

## Chi tiết digest

### 2026-10-12/agent-reach
Điểm: logic 3/5 · mạch lạc 4/5 · học được 3/5

**Học được:** lý do agent khó đọc web; ý tưởng backend dự phòng. **Thiếu:** cách cài.
1. L46–50 "Tự thử" không có lệnh cài `agent-reach`, chạy ngay `doctor`. → Thêm bước cài.
2. L58 "cờ --system" nhắc tới nhưng không có lệnh nào dùng. → Nêu lệnh đầy đủ.
3. L63–64 định nghĩa MCP, CDP mà thân bài không dùng. → Bỏ, hoặc giải thích "cookie".

### 2026-10-13-4/ai-website-cloner-template
Điểm: logic 3/5 · mạch lạc 4/5 · học được 3/5

**Học được:** quy trình Map–Observe–Build–Compare; không sao chép được backend. **Thiếu:** cách đưa URL cho agent.
1. L48–51 không có bước tải repo, `npm install` hay giao URL. → Thêm đủ chuỗi lệnh và câu yêu cầu mẫu.
2. L30 "AGENTS.md" là tệp, L37 nói skill nằm "ở một thư mục". → Thống nhất.
3. L49–51 ba lệnh không giải thích lệnh nào làm gì.

### 2026-10-14/ant-design-pro
Điểm: logic 4/5 · mạch lạc 3/5 · học được 2/5

**Học được:** đây là khung dựng trang quản trị React; bốn lệnh chạy thử. **Thiếu:** mở địa chỉ nào, có những mẫu gì.
1. L7 "tích hợp công cụ AI" không được giải thích ở đâu nữa. → Nêu cụ thể hoặc bỏ.
2. L17–23 "Nó chạy như thế nào" chỉ lặp lại lệnh cài. → Mô tả cách khung hoạt động.
3. L58 "npm run simple" xuất hiện đột ngột. → Giới thiệu trước khi cảnh báo.
4. L34–36 bài học chung chung ("cách cấu trúc một dự án React").

### 2026-10-16-3/videolingo
Điểm: logic 4/5 · mạch lạc 4/5 · học được 4/5

**Học được:** bốn chặng làm phụ đề, lồng tiếng; cách cài; chỗ phát sinh phí. **Thiếu:** thao tác cụ thể trên giao diện.
1. L112 "Chạy các bước xử lý" không nói bấm gì. → Trỏ rõ tới tài liệu ngay tại bước.
2. L123 "Cấu hình file `config.yaml`" nhưng không nói điền gì. → Nêu trường cần điền.
3. "LLM", "API", "ForcedAligner", "phản tư" không được giải thích. → Bổ sung từ khóa.
4. L170–193 phần bên trong lặp lại bốn chặng nhiều lần. → Gộp.

### 2026-10-16-3/vimax
Điểm: logic 3/5 · mạch lạc 4/5 · học được 4/5

**Học được:** chuỗi agent làm phim; cần ba loại khóa API; cách mở web. **Thiếu:** chi phí, thời gian ước tính.
1. L44 "chat qua OpenRouter… đều qua API của Google": mâu thuẫn. → Tách nhà cung cấp từng loại.
2. L44 nói `configs/idea2video.yaml`, L89 lại dùng `agent.local.yaml`. → Giải thích quan hệ.
3. L164 `vimax tui` sau `cd web`, `npm run dev`: không nhắc mở terminal mới, về thư mục gốc trước. → Ghi rõ.
4. L53–60 lặp mục Chuẩn bị. → Bỏ Bước 1.

### 2026-10-16-4/ui-ux-pro-max-skill
Điểm: logic 4/5 · mạch lạc 3/5 · học được 4/5

**Học được:** AI tra kho quy tắc để chọn màu, phông; cài, chạy, lưu hệ thiết kế. **Khó:** quá dài, nhiều biến thể đường dẫn.
1. L7 "79 phong cách UI có thể tìm, 50 đang dùng": không hiểu được. → Giải thích hoặc nêu một số.
2. L15 "Vấn đề nó giải quyết" không nêu khó khăn; "design intelligence" để tiếng Anh. → Viết lại từ nỗi đau.
3. L37 Node.js ghi là bắt buộc, dù L90 có đường Marketplace. → Nói rõ khi nào cần.
4. L135–209 bước nâng cao trộn với bước cơ bản. → Đánh dấu "tùy chọn".

### 2026-10-17-3/oh-my-claudecode
Điểm: logic 3/5 · mạch lạc 3/5 · học được 3/5

**Học được:** ba lệnh cài và lệnh `/autopilot`. **Thiếu:** nó khác Claude Code thường ra sao, tốn bao nhiêu.
1. L55 "không dán cả 2 dòng cùng lúc" nhưng khối lệnh chỉ có một dòng. → Sửa câu.
2. L81, L109 dùng CLI `omc` và cài qua npm, chưa hề hướng dẫn cài. → Thêm hoặc bỏ.
3. L124, L143 "Jev" được định nghĩa vòng vo; "Socratic", "flock" không giải thích.
4. L103 kiểm tra kết quả chỉ là "nhận lệnh và bắt đầu". → Nêu dấu hiệu thành công.

### 2026-10-17-5/rea
Điểm: logic 3/5 · mạch lạc 3/5 · học được 3/5

**Học được:** agent phân tích app qua MCP, kết luận kèm bằng chứng. **Thiếu:** ví dụ kết quả, giới hạn pháp lý.
1. L5 "soi mã nguồn" trái với L15 "không có mã nguồn". → Viết "soi ứng dụng".
2. Không lưu ý nào về bản quyền, điều khoản khi "tái hiện" tính năng app khác. → Thêm cảnh báo.
3. L62, L92 "Bạn sẽ thấy" bằng tiếng Anh. → Viết tiếng Việt.
4. L96–106 cài toàn cục đặt sau khi đã dùng, không nói tùy chọn; "decompiler", "mã giả" khó.

### 2026-10-17-5/supervision
Điểm: logic 2/5 · mạch lạc 3/5 · học được 2/5

**Học được:** thư viện chuẩn hóa kết quả nhận diện và vẽ khung. **Không làm được:** vẽ khung đầu tiên.
1. L60–78 Bước 2, 3 không có mã hay tên mô hình nên không làm theo được. → Thêm đoạn mã đầy đủ.
2. L90 dùng `dataset` chưa hề tạo. → Thêm lệnh nạp.
3. L94 "(700, 150, 150)" không có bối cảnh; mục tiêu L11 không nhắc tập dữ liệu. → Bỏ hoặc giải thích.
4. L36 nhãn liên kết hỏng "Python=3.10".

### 2026-10-17-7/agency-agents-zh
Điểm: logic 2/5 · mạch lạc 3/5 · học được 2/5

**Học được:** có kho vai trò AI tiếng Trung, cài bằng script. **Thiếu:** tải về và gọi chuyên gia thế nào.
1. L48 yêu cầu mở "thư mục gốc agency-agents-zh" nhưng không có bước tải. → Thêm `git clone`.
2. L85 "kích hoạt chế độ làm việc với chuyên gia" không có cách làm. → Thêm câu gọi mẫu.
3. L27 Claude Code cài trực tiếp nhưng không có lệnh; L89 chỉ chép marketing. → Đưa lệnh.
4. L120 "DAG" không xuất hiện trong bài.

### 2026-10-21/ecc
Điểm: logic 3/5 · mạch lạc 3/5 · học được 2/5

**Học được:** cài bằng `npx`, chỉ chọn một cách cài. **Thiếu:** ECC thực sự thêm kỹ năng gì.
1. L86 "Chạy lệnh liệt kê plugin" không ghi lệnh; tới L94 mới có. → Đưa `/plugin list` vào bước.
2. Không nêu một kỹ năng, lệnh hay ví dụ sử dụng nào. → Thêm ví dụ sau cài đặt.
3. L126–128 cùng một ý "đúng một phương pháp" lặp lại; các phương pháp không được liệt kê.
4. L50 chỉ hướng dẫn PowerShell, bỏ macOS/Linux.

### 2026-11-07/replica-skill
Điểm: logic 2/5 · mạch lạc 2/5 · học được 2/5

**Học được:** quy trình clone "phòng sạch" gồm nhiều skill. **Không làm được:** gọi skill trong Claude.
1. L7, L197–202 để nguyên tiếng Anh. → Viết tiếng Việt.
2. L69 rồi L83: không có `cd replica-skill`, nên đường dẫn script sẽ sai. → Thêm bước.
3. L97–125 đòi `features.csv`, `reviews.csv`, `tokens.json` chưa ai tạo; so ảnh trước khi có bản clone. → Đặt recon, build trước.
4. L5 "11 skill" nhưng bảng chỉ sáu; không có câu lệnh gọi skill.

### 2026-10-13-2/scrapling
Điểm: logic 4/5 · mạch lạc 4/5 · học được 3/5

**Học được:** bộ chọn tự tìm lại phần tử; tách tải trang, bóc tách, điều phối.
1. "Tự thử": "README không đưa lệnh cài đặt rõ ràng" → không thử được gì. Thêm một ví dụ có trong README, hoặc bỏ mục.
2. Dòng 7 nói "vượt rào cản bot", nhưng "Lưu ý" chỉ tích hợp sẵn Cloudflare Turnstile. Nêu giới hạn ngay đầu bài.
3. "headless", "network idle", "backoff", "CSS/XPath" chưa giải thích.
4. "tự đổi biển số… khi gặp trạm kiểm soát" gợi ý lẩn tránh, thiếu lời nhắc tôn trọng điều khoản trang web.

### 2026-10-13/voicestudio
Điểm: logic 3/5 · mạch lạc 4/5 · học được 3/5

**Học được:** làm giọng nói ngay trên máy, lợi ích riêng tư, cần khoảng 5 GB khi chạy CPU.
1. Dòng 11 hứa "ứng dụng desktop trọn gói", nhưng "Tự thử" là "bản phát triển từ mã nguồn". Chỉ cách cài bản đóng gói nếu README có.
2. `bun install` không có bước tải mã nguồn, vào thư mục.
3. "Bun", "MCP", "Local API": người phổ thông không biết; Bun không được giải thích.
4. "phiên âm" dùng cho việc chép lời; nên viết "chuyển giọng nói thành chữ".

### 2026-10-16-2/flowkit
Điểm: logic 3/5 · mạch lạc 3/5 · học được 3/5

**Học được:** ý tưởng cầu nối trình duyệt qua extension; ảnh tham chiếu giữ nhân vật nhất quán.
1. `export FLOW_PROJECT_ID=<that uuid>`: "that uuid" chưa hề giới thiệu; cách lấy chỉ nhắc sau đó ở "Lưu ý".
2. Nạp extension và đăng nhập viết sau khối lệnh dù phải làm "trước khi kích hoạt"; thiếu bước tải mã nguồn.
3. "RPC", "batchexecute", "WebSocket", "Omni Flash", "Veo" quá dày hoặc không giải thích.
4. Lỗi chữ "tính đồng quán" → "tính đồng nhất".

### 2026-10-16-3/moneyprinterturbo
Điểm: logic 4/5 · mạch lạc 4/5 · học được 5/5

**Học được:** cài, nhập khóa API, tạo video đầu tiên, xử lý ba lỗi.
1. "README ghi nếu vi phạm bản quyền thì xóa": không rõ ai xóa cái gì.
2. "Pexels（免费）" và chủ đề mẫu tiếng Trung gây khó; chú thích nghĩa.
3. Bước 5 bảo PowerShell chạy `.\webui.bat`, CMD chạy `webui.bat`: viết gọn thành một hướng dẫn rõ.
4. "Docker", "faster-whisper", "venv + pip" chưa giải thích.

### 2026-10-16-3/pyvideotrans
Điểm: logic 4/5 · mạch lạc 3/5 · học được 4/5

**Học được:** bốn chặng dịch video; hai cách cài; lệnh cho từng chặng.
1. Bước 4 gộp lệnh macOS/Linux và Windows vào một khối `bash`: dễ chạy cả hai. Tách ra.
2. Bước 2 có `brew uninstall --ignore-dependencies ffmpeg` không cảnh báo có thể ảnh hưởng phần mềm khác; Homebrew chưa được nhắc trước.
3. Hai nhánh A/B đánh số liền 1–9, người đọc phải tự lọc "bỏ qua". Tách thành hai lộ trình.
4. "vtv", "Whisper cho .NET", "CUDA", "cuDNN" chưa giải thích.

### 2026-10-16-3/wan2-2
Điểm: logic 3/5 · mạch lạc 4/5 · học được 4/5

**Học được:** tạo video cục bộ cần GPU ít nhất 24GB; quy trình tải mã, mô hình, chạy lệnh.
1. "Lưu ý" nói mô hình khác "tải theo cùng cách", bước 4 lại nói "không có lệnh cho TI2V-5B". Thống nhất.
2. Bước 3 cài công cụ tải dòng lệnh nhưng bước 4 chỉ hướng dẫn tải tay: bước thừa.
3. Không chỉ cách cài Python/PyTorch; người không chuyên dừng ở đây.
4. Dòng 160 hiện `\--ckpt_dir` (thừa dấu thoát); "MoE", "FSDP" không giải thích.

### 2026-10-16-4/impeccable
Điểm: logic 4/5 · mạch lạc 2/5 · học được 3/5

**Học được:** AI hay tạo giao diện giống nhau; cài skill, chạy audit/polish, quét bằng CLI.
1. Quá dài và dày; cảnh báo dùng "roll", "hook", "engine", "live" trước khi giải thích. Chuyển "Bên trong" lên trước.
2. "yêu cầu roll luôn xảy ra, còn bản ghi gửi đi tắt được": người đọc không hiểu dữ liệu nào được gửi.
3. Lệnh gõ trong công cụ AI nằm trong khối `bash`, dễ gõ nhầm vào terminal.
4. "1 là có đích không quét được", "comp-first": khó hiểu.

### 2026-10-17-2/agent-orchestrator
Điểm: logic 3/5 · mạch lạc 3/5 · học được 3/5

**Học được:** mỗi agent một nhánh và worktree; theo dõi CI trên Kanban.
1. Tên sản phẩm (Agent Orchestrator) không xuất hiện trong tiêu đề hay thân bài, chỉ ở đường dẫn nguồn.
2. "Lưu ý" bắt cài CLI cho từng agent, nhưng danh sách chuẩn bị và các bước không có.
3. Cần "Kho lưu trữ Git", nhưng dòng 96 nói "thư mục độc lập không cần repo".
4. Bước 2 "Trỏ ứng dụng tới repository" quá chung; không nói cách hợp nhất dù hứa "đến hợp nhất mã nguồn".

### 2026-10-17/orca
Điểm: logic 3/5 · mạch lạc 3/5 · học được 3/5

**Học được:** chạy nhiều agent song song rồi chọn kết quả tốt nhất.
1. Bước 1 bảo "gõ lệnh yay" nhưng không có lệnh yay nào.
2. Bước 2–3 chỉ nêu tên tính năng, không nói bấm gì, gõ lệnh gì.
3. "ADE", "WebGL", "Ghostty", "scrollback", "relay": thuật ngữ dày; ADE chỉ giải nghĩa cuối bài.
4. "khởi tạo từ năm 2026 và có lượng lớn open issues": không nói người đọc nên lưu ý gì.

### 2026-10-24/kestra
Điểm: logic 4/5 · mạch lạc 4/5 · học được 3/5

**Học được:** Kestra điều phối công việc bằng YAML; chạy bằng Docker ở cổng 8080.
1. Lệnh `--user=root` kèm `/var/run/docker.sock` cấp quyền rất rộng trên máy mà không cảnh báo.
2. Bước 3 "Tạo một flow mới" không nói bấm ở đâu, chạy thế nào.
3. Tiêu đề hoàn toàn tiếng Anh: "Orchestrate everything everywhere with Kestra".
4. "AI Copilot" xuất hiện đột ngột ở "Làm tiếp"; "ETL", "Maven Central" chưa giải thích.

### 2026-10-28/peach
Điểm: logic 3/5 · mạch lạc 4/5 · học được 3/5

**Học được:** quản lý kho video cục bộ, tự lấy thông tin và ảnh bìa.
1. Chuẩn bị nêu Docker/NAS và chạy từ mã nguồn, nhưng không có bước nào cho hai cách này.
2. Bước 1 nói Windows hoặc macOS nhưng chỉ đưa liên kết Windows.
3. Cảnh báo "chưa được ký… chưa được công chứng" không nói cách mở ứng dụng.
4. "mã video", "NFO", "SMB", "PikPak" chưa giải thích; không rõ video nào nhận diện được.

### 2026-11-07/firecrawl
Điểm: logic 2/5 · mạch lạc 4/5 · học được 3/5

**Học được:** Firecrawl biến trang web thành Markdown/JSON; bốn chức năng chính.
1. Bước 2 chạy `firecrawl search` nhưng chưa hề cài công cụ dòng lệnh: không làm theo được.
2. Lấy khóa API xong không nói đặt khóa vào đâu.
3. Gọi là "nguồn mở" nhưng "Phụ thuộc vào dịch vụ máy chủ trực tuyến", không giải thích quan hệ giữa hai điều.
4. Lỗi chữ: "TÌm Kiếm" (tiêu đề), "Bằng Cân Lệnh" → "Câu Lệnh".

### 2026-10-13-3/playwright
Điểm: logic 4/5 · mạch lạc 4/5 · học được 3/5

Học được: một kịch bản chạy trên ba engine, tự chờ, cô lập phiên.
Thiếu: cách viết bài test đầu tiên.

1. "locators", "assertions", "flaky test", "E2E" (dòng 21, 36, 42) không giải thích → chú giải tại chỗ.
2. AI/MCP xuất hiện đột ngột ở bước 4 (dòng 24), phần "Vấn đề" không nhắc → nêu từ đầu.
3. Yêu cầu Node.js (dòng 58) đứng sau lệnh "Tự thử" → đưa lên trước.

### 2026-10-13-5/oh-my-claudecode
Điểm: logic 3/5 · mạch lạc 3/5 · học được 2/5

Học được: chia việc thành lập kế hoạch, thực thi, kiểm định.
Thiếu: cài plugin, điều kiện cần có.

1. Khối `bash` (dòng 46–50) trộn lệnh terminal với `/autopilot` trong phiên Claude Code → tách hai khối.
2. Không nêu phải có Claude Code và tài khoản trước khi chạy → thêm mục chuẩn bị.
3. "ralplan", "khóa advisory trên nhân hệ điều hành" (dòng 22–23) khó hiểu → diễn giải.
4. "named autopilot profiles" (dòng 56) chưa từng giới thiệu.

### 2026-10-14/deepseek-harness
Điểm: logic 3/5 · mạch lạc 3/5 · học được 2/5

Học được: đây là khung AI agent dạng plugin, chạy bằng một lệnh.
Thiếu: agent làm được gì, plugin ghép ra sao.

1. Tiêu đề hứa "khám phá kiến trúc" nhưng chỉ lặp "mọi thứ là plugin" (dòng 7, 22, 30, 34) → cho một ví dụ plugin.
2. "mô hình lập trình kết hợp không gian - thời gian" (dòng 61) vô nghĩa với người đọc.
3. "kiểm tra các thông báo bảo mật" (dòng 56): không nói ở đâu, rủi ro gì.
4. "Python" (dòng 40) không xuất hiện ở đâu khác.

### 2026-10-16-4/playwright-mcp
Điểm: logic 4/5 · mạch lạc 4/5 · học được 4/5

Học được: khai báo MCP, đọc trang bằng cấu trúc, rủi ro bảo mật.
Thiếu: một câu nhắc mẫu và kết quả mong đợi.

1. "✅ Với VS Code…" (dòng 102) nằm dưới lệnh Claude Code → chuyển lên mục VS Code.
2. Các cách thay thế (bước 2/3, 6/7) đánh số như tuần tự → gọi là "Cách A/B".
3. "Mở địa chỉ: …/mcp" (dòng 171) thực ra là url để khai báo → đổi nhãn.
4. "không phải ranh giới bảo mật" lặp bốn lần; "RCE", "schema" không giải thích.

### 2026-10-16/flowkit
Điểm: logic 3/5 · mạch lạc 3/5 · học được 1/5

Học được: tiện ích Chrome làm cầu nối cho chương trình Python.
Thiếu: cài đặt, dùng, đầu ra video.

1. Dòng 5 hứa "từ kịch bản đến YouTube hoàn chỉnh" nhưng không bước nào nói về kịch bản, ghép hay đăng.
2. Không có cách thử (dòng 46) → ghi rõ đây chỉ là bài giới thiệu.
3. "RPC", "batchexecute", "reCAPTCHA" dồn dập (dòng 23) → nói bằng lời thường.
4. "Veo", "API hàng loạt mới" (dòng 53) xuất hiện không giới thiệu.

### 2026-10-17-4/oh-my-claudecode
Điểm: logic 3/5 · mạch lạc 3/5 · học được 4/5

Học được: cài plugin, bật đội, chạy /team, phân biệt hai runtime.
Thiếu: cách mở tmux, lấy tên đội.

1. Bước 3 trỏ tới bước 7 (dòng 89) → đưa cài `omc` lên trước hoặc bỏ nhánh này.
2. Dòng 140 ("liệt kê cả hai bề mặt") không hiểu được → viết lại.
3. "executor", "team-prd", "Jev", "/goal, Execute, Verify" không giải thích.
4. Giọng "README dặn/nói" dày đặc làm loãng hướng dẫn.

### 2026-10-17-5/chat-on-steroids
Điểm: logic 3/5 · mạch lạc 3/5 · học được 3/5

Học được: ChatGPT có thể sửa tệp, chạy lệnh trên máy; rủi ro toàn quyền.
Thiếu: cách tạo tunnel và API key.

1. "theo hướng dẫn" (dòng 88) không chỉ ra hướng dẫn nào; API key không có trong mục chuẩn bị, không nói phí.
2. "7 bước" (dòng 55, 60) lẫn với 5 bước của bài; "các bước 2–3 của Setup" dễ nhầm.
3. "Core", "Goal", "Loop" (dòng 84, 130) dùng trước hoặc không giải thích.
4. Bước 1 không nói cài thế nào.

### 2026-10-17-6/orca
Điểm: logic 4/5 · mạch lạc 3/5 · học được 3/5

Học được: ý tưởng mỗi agent một worktree, so kết quả, cách cài.
Thiếu: thao tác thật trong app.

1. "README không ghi/không nói" lặp liên tục (bước 4, 6, 7, kiểm tra) → gộp một câu đầu bài.
2. Bước 7 liệt kê `snapshot`, `click`, `fill` mà không nói để làm gì.
3. "Relay" lặp nhiều lần, định nghĩa vòng tròn (dòng 175).
4. Không lưu ý năm agent có thể tốn gấp nhiều lần chi phí.

### 2026-10-24/opengym
Điểm: logic 4/5 · mạch lạc 5/5 · học được 4/5

Học được: tự chạy app bằng Docker và mở ở cổng 8080.
Thiếu: cách bật HTTPS để dùng trên điện thoại.

1. Dùng `git clone` nhưng mục chuẩn bị chỉ có Docker → thêm Git.
2. "Cấu hình HTTPS trong file .env" (dòng 123) không nói sửa biến nào.
3. "JSON document và revision" (dòng 148) xuất hiện lần đầu ở phần kết, bài không hề giải thích.
4. "amd64 hoặc arm64", "passkeys" không giải nghĩa.

### 2026-10-31/hermes-agent
Điểm: logic 3/5 · mạch lạc 4/5 · học được 3/5

Học được: cài bằng một lệnh và mở giao diện chat.
Thiếu: chọn mô hình/khóa API, Telegram, "tự học".

1. Bước 3 bảo trò chuyện ngay, nhưng chọn mô hình nằm ở "Làm tiếp" (dòng 97) → đưa vào các bước.
2. Có điều kiện "Windows nguyên bản" (dòng 36) nhưng không có lệnh PowerShell.
3. `source ~/.bashrc` không nói gì cho người dùng zsh (macOS).
4. Dòng 5 nhấn mạnh Telegram và tự học, thân bài gần như không chỉ cách.

### 2026-11-14/esp32-iphone-agent
Điểm: logic 3/5 · mạch lạc 4/5 · học được 3/5

Học được: AI nhìn qua AirPlay, bấm qua chuột USB giả lập.
Thiếu: tải mã nguồn, cáp nối, dữ liệu đi đâu.

1. Lỗi chữ "goz hộ bạn" (dòng 5) → "gõ".
2. `hardware/flash.sh` (dòng 61) cần tải repo trước, không bước nào nói.
3. "nếu không dùng Mac" (dòng 66): chưa hề nói lệnh trên dành cho Mac.
4. Không cảnh báo ảnh màn hình gửi tới AI; "Free line" (dòng 106) không giải thích.

### 2026-11-14/huginn
Điểm: logic 2/5 · mạch lạc 2/5 · học được 2/5

Học được: agent truyền sự kiện cho nhau; chạy thử bằng Docker.
Thiếu: tạo agent đầu tiên.

1. Bước 3–7 (cài từ mã nguồn) đánh số nối tiếp Docker → tách hai lộ trình.
2. "bản fork" (dòng 78) và `.env.example` cần fork/clone/cd, không bước nào có.
3. Chuẩn bị thiếu Git, Ruby/bundle dù dùng ở bước 3–7.
4. "Không giữ worker chạy miễn phí…" (dòng 28) tối nghĩa.

### 2026-11-18/skill-recorder
Điểm: logic 3/5 · mạch lạc 3/5 · học được 3/5

Học được: ghi thao tác, bấm Analyze để tạo Skill; cảnh báo lộ mật khẩu.
Thiếu: tải mã nguồn, dùng Skill ở đâu.

1. "mã nguồn đã tải về" (dòng 52) mà không có bước tải.
2. Bước 2–3 kiểm bản quyền, chạy test là việc của lập trình viên → chuyển thành tùy chọn.
3. "Dùng Copilot CLI" (dòng 7, 152) với "không cần tài khoản Copilot" (dòng 172) gây rối → giải thích.
4. "frontmatter", "Scout", "Cowork" không giải thích.
