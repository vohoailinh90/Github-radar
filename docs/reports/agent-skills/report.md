---
id: R13
title: Agent Skills: quy trình kỹ sư lâu năm viết sẵn cho agent lập trình
topic: ky-thuat
date: 2026-12-24
---
# Agent Skills: quy trình kỹ sư lâu năm viết sẵn cho agent lập trình

## Dành cho người mới

Phần này viết cho người đọc phổ thông. Lệnh lấy từ README ở commit đã ghim [S1]; nhận định về đối tượng, độ khó và chi phí là **suy luận** của người viết. Người viết chưa cài và chưa chạy bộ này.

- **Là gì:** 26 tập “hướng dẫn làm việc” viết sẵn để trợ lý AI viết mã theo trình tự của một kỹ sư lâu năm: làm rõ yêu cầu, lập kế hoạch, viết từng phần nhỏ, kiểm thử, xem xét rồi mới phát hành [S1].
- **Ai nên đọc tiếp:** người đang dùng trợ lý AI để làm phần mềm, hoặc quản lý một nhóm làm như vậy. Nếu bạn chỉ trò chuyện với AI và không viết mã, có thể bỏ qua.
- **Chi phí:** bộ hướng dẫn miễn phí theo giấy phép MIT [S24]. Trợ lý AI đi kèm (ví dụ Claude Code) có thể tính phí theo gói hoặc theo lượng dùng; lệnh `/ship` gọi ba trợ lý phụ cùng lúc nên tốn thêm [S12].
- **Độ khó:** dễ cài, khó ở chỗ phải đọc và duyệt những gì trợ lý viết ra (bản yêu cầu, kế hoạch, kết quả xem xét).

**Thử lần đầu** (trên Claude Code)

1. Mở Claude Code trong một thư mục dự án thử, không phải dự án đang chạy thật.
2. Trong khung trò chuyện của Claude Code (không phải cửa sổ Terminal), gõ `/plugin marketplace add addyosmani/agent-skills`, rồi gõ `/plugin install agent-skills@addy-agent-skills` [S1].
3. Mở phiên mới, gõ `/spec` kèm một việc nhỏ, ví dụ: “thêm nút đổi giao diện sáng/tối” [S1] [S11].

**Dấu hiệu đã chạy được:** theo tệp lệnh `/spec`, trợ lý hỏi về mục tiêu, tiêu chí nghiệm thu và giới hạn, viết `SPEC.md` rồi chờ bạn xác nhận, thay vì viết mã ngay [S11]. Người viết suy ra từ tệp, chưa chạy.

**Nếu gặp lỗi khi cài:** README ghi rằng kho ứng dụng tải repo qua SSH; nếu bạn chưa có khóa SSH trên GitHub, hãy dùng địa chỉ đầy đủ `https://github.com/addyosmani/agent-skills.git` ở bước 2 [S1].

**Từ cần biết:** **skill** (kỹ năng): tệp hướng dẫn trợ lý đọc khi cần. **agent** (trợ lý): AI tự làm nhiều bước, ví dụ đọc mã rồi sửa. **spec**: bản yêu cầu viết ra trước khi làm. **commit**: một lần lưu mã có ghi chú. **persona**: trợ lý phụ đóng một vai, ví dụ người duyệt bảo mật.

## Tóm tắt

Agent Skills là gì, dùng thế nào, và chỗ nào nên dè dặt? README gọi đây là bộ “kỹ năng kỹ thuật cấp sản xuất cho agent viết mã”, mã hóa quy trình, cổng chất lượng và thói quen mà kỹ sư lâu năm dùng [S1]. Người tạo là Addy Osmani, cùng hai cộng tác viên Federico Bartoli và Joan León [S1]. Nhìn vào tệp, đó là 26 tệp `SKILL.md` (khoảng 54.600 từ), 10 lệnh tắt, 5 persona và một bộ bài đánh giá; không có ứng dụng nào chạy riêng [S1] [S22].

Ý lớn nhất: đừng tin trợ lý tự nhớ làm đúng quy trình; hãy viết quy trình thành văn bản, liệt kê sẵn những cái cớ nó hay dùng để bỏ bước, và đòi bằng chứng trước khi coi là xong [S1] [S3]. Cái giá là nhiều bước hơn, nhiều chữ hơn để trợ lý đọc, và phần duyệt vẫn do bạn làm.

Mỗi khẳng định mang một trong ba nhãn. **Nguồn: repo** nghĩa là đọc trực tiếp từ một tệp ở commit `702dac3` (22/12/2026, nhánh `main`). **Người viết đếm** là con số tính bằng lệnh trên bản đã tải. **Suy luận** là nhận định của người viết, không phải điều repo tuyên bố. Mọi mô tả hành vi là “đọc tệp, chưa chạy”.

## Hồ sơ nhanh

| Mục | Giá trị | Nhãn |
|---|---|---|
| Là gì | 26 skill (25 theo vòng đời, 1 skill điều phối), 10 lệnh tắt, 5 persona, 7 danh sách kiểm tra theo README | Nguồn: repo [S1] |
| Phiên bản | 0.6.21; giấy phép MIT | Nguồn: repo [S18] [S24] |
| Tác giả | Addy Osmani, cùng Federico Bartoli và Joan León | Nguồn: repo [S1] |
| Chạy trên | Claude Code, Cursor, Codex, Gemini CLI, Copilot, Windsurf, OpenCode, Kiro và vài công cụ khác | Nguồn: repo [S1] |
| Quy mô | 300 tệp; 138 tệp trong `evals/`, 55 trong `skills/` | Người viết đếm |
| Văn bản skill | 26 tệp `SKILL.md`, khoảng 54.600 từ | Người viết đếm |
| Sao trên GitHub | 126.569 sao, 13.160 fork (24/12/2026) | GitHub [S26] |

## Sáu chặng từ ý tưởng đến phát hành

README vẽ vòng đời thành sáu chặng: Define (làm rõ), Plan (kế hoạch), Build (viết), Verify (kiểm chứng), Review (xem xét), Ship (phát hành), ứng với các lệnh `/spec`, `/plan`, `/build`, `/test`, `/review`, `/ship` [S1]. Ngoài sáu lệnh đó còn `/constraints` (đặt chuẩn chất lượng), `/webperf` (soát tốc độ trang), `/a11y` (soát khả năng tiếp cận) và `/code-simplify` (làm gọn mã) [S1]. Skill cũng tự kích hoạt theo việc đang làm: thiết kế API thì gọi skill thiết kế API, làm giao diện thì gọi skill giao diện [S1].

**Chặng 1, làm rõ.** `interview-me` hỏi mỗi lần một câu, kèm câu đoán của trợ lý và mức tự tin, cho đến khi đạt khoảng 95% về ý định thật; câu “tùy bạn” không được tính là đồng ý [S7]. `spec-driven-development` viết bản yêu cầu trước khi viết mã, gồm mục tiêu, lệnh, cấu trúc dự án, phong cách mã, cách kiểm thử và giới hạn; mỗi bước có người duyệt [S4]. Với dự án lớn, nó đòi một bản đồ chia mô-đun được duyệt trước khi viết spec cho từng mô-đun [S4].

**Chặng 2, lập kế hoạch.** `planning-and-task-breakdown` vẽ đồ thị phụ thuộc, cắt việc theo “lát dọc” (mỗi lát chạy được từ đầu đến cuối), viết tiêu chí nghiệm thu cho từng việc và đặt điểm dừng kiểm tra [S5].

**Chặng 3, viết.** `incremental-implementation` làm từng lát mỏng: viết, kiểm thử, xác minh, commit [S1]. `/build` làm một việc rồi dừng [S10].

**Chặng 4, kiểm chứng.** `test-driven-development` bắt viết bài kiểm thử thất bại trước, rồi viết mã vừa đủ để qua, rồi mới dọn mã; sửa lỗi cũng phải dựng lại lỗi bằng kiểm thử trước [S3]. README nêu tỷ lệ kim tự tháp kiểm thử 80/15/5 [S1].

**Chặng 5, xem xét.** `code-review-and-quality` xét năm trục: đúng, dễ đọc, kiến trúc, bảo mật, hiệu năng; gợi ý một thay đổi khoảng 100 dòng là dễ duyệt, 1.000 dòng thì nên tách [S6]. Mỗi nhận xét gắn mức nghiêm trọng: Critical chặn gộp, không nhãn là bắt buộc sửa, rồi Optional/Consider, Nit và FYI [S6].

**Chặng 6, phát hành.** `shipping-and-launch` có danh sách trước khi phát hành, cờ tính năng (bật tắt tính năng mà không cần triển khai lại) và phát hành từng bậc kèm cách quay lui [S8].

## Cài đặt và cách skill được chọn

Cách nhanh nhất theo README là `npx skills add addyosmani/agent-skills`; thêm `--list` để xem trước, hoặc `--skill <tên>` để lấy một skill [S1]. Claude Code có đường cài riêng qua kho plugin; Codex có hai lệnh `codex plugin marketplace add` và `codex plugin add agent-skills@agent-skills` [S1]. Công cụ khác thì sao chép tệp skill vào đúng chỗ công cụ đó đọc [S1].

Claude Code và Codex tự chọn skill dựa vào phần mô tả đầu tệp. Repo có script `hooks/session-start.sh` nạp skill điều phối `using-agent-skills` khi mở phiên, nhưng chính script ghi rằng plugin **không** tự gắn nó, vì sẽ thành hai bộ chọn skill chồng nhau; chỉ nên gắn trên công cụ không tự chọn được [S13]. Hướng dẫn cài cũng khuyên không dán skill điều phối vào chỉ dẫn luôn bật nếu công cụ đã tự chọn [S22].

Skill điều phối là một sơ đồ rẽ nhánh từ “chưa biết mình muốn gì” đến “đang phát hành”, cùng sáu hành vi bắt buộc: nêu giả định, dừng khi mơ hồ, phản đối khi có lý do, giữ đơn giản, không đụng ngoài phạm vi, kiểm chứng chứ không đoán [S2].

Với dự án đã chạy lâu, tài liệu áp dụng khuyên đi từng bước, bắt đầu bằng các skill chỉ đọc và bảo vệ mã, rồi mới đến skill sửa mã; và không nạp cả 26 skill vào mọi phiên [S23].

## Một skill được viết thế nào

README mô tả mỗi tệp gồm: Overview, When to Use, Process (các bước), Rationalizations (lời viện cớ kèm phản bác), Red Flags (dấu hiệu đang đi sai) và Verification (bằng chứng phải có) [S1]. Ví dụ từ TDD: cớ “viết xong rồi mới viết test” được đáp: sẽ không viết, và test viết sau thường kiểm cách cài đặt chứ không kiểm hành vi [S3]. Ví dụ từ spec: cớ “việc đơn giản, không cần spec” được đáp: spec có thể chỉ hai dòng, nhưng vẫn cần tiêu chí nghiệm thu [S4].

Người viết đếm: 25 trong 26 tệp có đủ ba mục Rationalizations, Red Flags và Verification; tệp điều phối không có mục nào trong ba [S2].

Ngoài tiêu chí riêng của từng việc, bộ này có một danh sách “xong nghĩa là gì” áp cho mọi thay đổi: test qua, không làm hỏng cái cũ, đã chạy thử, tài liệu đã cập nhật [S2] [S25].

Một skill không nạp hết từ đầu: `SKILL.md` là cửa vào, tài liệu phụ chỉ đọc khi cần để tiết kiệm token (đơn vị tính chữ mà mô hình đọc) [S1]. Suy luận: 54.600 từ là khá nhiều, nên việc chỉ nạp theo nhu cầu là điều kiện để bộ này dùng được.

## Từ kế hoạch đến phát hành

`/build` làm việc kế tiếp rồi dừng: đọc tiêu chí, viết test thất bại, viết mã, chạy cả bộ test, build, commit [S10]. `/build auto` tạo kế hoạch nếu chưa có, xin duyệt **một lần**, rồi làm hết các việc, mỗi việc vẫn một test và một commit riêng [S10]. Nó đòi có spec ở đường dẫn quy định và cây làm việc sạch trước khi bắt đầu; câu trả lời lưng chừng như “trông cũng được” không tính là duyệt [S10].

Nó dừng lại hỏi khi: test không qua hoặc build hỏng mà không có cách sửa rõ; spec mơ hồ hay cần quyết định chưa có trong spec; hoặc việc rủi ro hay không đảo ngược được (đăng nhập, quyền, xóa dữ liệu, thanh toán, triển khai, khóa bí mật) [S10].

Ở chặng phát hành, trình tự là: môi trường thử, lên thật nhưng tắt cờ, bật cho nội bộ, bật cho 5% người dùng, tăng 25, 50, 100%, rồi theo dõi một tuần và gỡ cờ [S8]. Bảng ngưỡng đi kèm nói khi nào đi tiếp, giữ lại hay quay lui, ví dụ tỷ lệ lỗi hơn gấp đôi mức nền thì quay lui [S8].

## Persona và lệnh /ship

Năm persona là: người duyệt mã, kỹ sư kiểm thử, người soát bảo mật, người soát hiệu năng web và người soát khả năng tiếp cận [S1]. Hai persona cuối chạy qua `/webperf` và `/a11y` [S1].

`/ship` gọi ba persona đầu (duyệt mã, bảo mật, kiểm thử) chạy song song, mỗi người một ngữ cảnh riêng, rồi trợ lý chính gộp báo cáo thành quyết định GO hoặc NO-GO kèm kế hoạch quay lui [S12]. Phát hiện Critical mặc định là NO-GO trừ khi bạn nhận rủi ro; chỉ được bỏ bước song song khi thay đổi chạm tối đa 2 tệp, dưới 50 dòng và không đụng đăng nhập, thanh toán, dữ liệu hay cấu hình [S12]. Ví dụ tệp persona duyệt mã đặt vai “kỹ sư staff” và xét năm chiều như skill xem xét [S16]. Persona không tự gọi nhau; việc điều phối nằm ở lệnh [S12].

## Ai chấm điểm bộ skill

Đây là phần khác biệt đáng chú ý: repo có ba tầng đánh giá [S20]. Tầng 1 kiểm cấu trúc tệp. Tầng 2 kiểm xem câu người dùng hay nói có dẫn đúng skill và hai mô tả có giẫm lên nhau không; chạy tự động mỗi lần đổi mã với mức tối thiểu 95% xếp hạng nhất. Tầng 3 chạy trợ lý thật rồi chấm theo danh sách kỳ vọng, chạy khi cần vì tốn tiền [S20]. Người viết đếm 26 tệp ca đánh giá và 16 ca trong `evals/plugin/`.

Tài liệu đánh giá cũng ghi các lần đo của chính dự án cho thấy tự kích hoạt không chắc chắn. Ví dụ, sau khi công cụ cập nhật, câu dán một lỗi chỉ kích hoạt skill TDD 1 trên 6 lần; viết lại phần mô tả đưa lên 6 trên 6 [S20]. Với tối ưu hiệu năng, mô tả cũ kích hoạt 0 trên 12, mô tả mới 12 trên 12 [S20]. Các con số này do dự án tự đo, người viết không kiểm lại.

## An toàn và quyền riêng tư

Phần cài qua plugin gồm văn bản skill, lệnh và persona; khai báo plugin không liệt kê hook nào [S18]. Thư mục `hooks/` chứa script tùy chọn: nạp skill điều phối, che đoạn mã không cho sửa (`simplify-ignore`) và lưu đệm tài liệu đã tải (`sdd-cache`), người dùng phải tự thêm vào cài đặt [S13] [S14] [S15]. Hook lưu đệm gọi mạng bằng `curl` để hỏi máy chủ tài liệu xem trang đã đổi chưa, chỉ dùng lại bản lưu khi máy chủ trả lời “không đổi” [S14] [S17]; hook che mã sửa tạm tệp trên đĩa trong phiên, nên nhờ người có kỹ thuật đọc trước khi bật [S15].

Skill bảo mật chia ba mức: luôn làm (kiểm tra đầu vào, băm mật khẩu…), hỏi trước (đổi đăng nhập, lưu dữ liệu cá nhân, mở CORS…), không bao giờ (commit khóa bí mật, ghi mật khẩu vào nhật ký…) [S9]. Đây là chỉ dẫn bằng chữ, không phải rào kỹ thuật (suy luận). Skill kiểm thử trên trình duyệt cảnh báo: nếu gắn vào Chrome đang dùng, trợ lý thấy mọi cửa sổ đã đăng nhập; nên dùng hồ sơ riêng [S21].

## Phản biện

1. **“Mọi skill đều có” bảng viện cớ và bằng chứng.** README viết vậy [S1], nhưng tệp điều phối không có cả ba mục [S2] (người viết đếm: 25 trên 26).
2. **Số danh sách kiểm tra.** README nói 7 [S1], thư mục `references/` ở commit này có 8 tệp; tệp dư là `agent-first-clis.md` (người viết đếm).
3. **“Tự kích hoạt”.** README nói skill tự kích hoạt theo việc đang làm [S1]; chính tài liệu đánh giá cho thấy nhiều câu nói bình thường không kích hoạt cho tới khi mô tả được viết lại, và còn phụ thuộc phiên bản công cụ [S20]. Nếu cần chắc, hãy gọi lệnh hoặc tên skill (suy luận).
4. **Bảng so sánh tự viết.** `docs/comparison.md` đối chiếu với Superpowers và bộ của Matt Pocock là của chính dự án; nó tự ghi là muốn công bằng và dẫn một thử nghiệm đơn lẻ của một người, không phải benchmark [S19].
5. **Chi phí quy trình.** Với việc rất nhỏ, spec, kế hoạch và ba persona có thể lâu hơn chính việc đó (suy luận). Repo cho phép bỏ bước ở một số trường hợp, ví dụ TDD không áp cho đổi cấu hình hay tài liệu [S3].
6. **Chưa có số đo “làm ra phần mềm tốt hơn”.** Các đánh giá đo việc skill được chọn và trợ lý theo đúng bước; người viết không thấy số đo chất lượng sản phẩm cuối (suy luận, sau khi đọc [S20]).

## Điều cần nhớ

- Agent Skills là **thư viện văn bản quy trình**, không phải phần mềm chạy riêng [S1].
- Vòng đời sáu chặng: làm rõ, kế hoạch, viết, kiểm chứng, xem xét, phát hành [S1].
- Ba cơ chế chính: lời viện cớ có sẵn phản bác, bằng chứng bắt buộc, điểm người duyệt [S1] [S4].
- `/build auto` chỉ xin duyệt một lần nhưng vẫn dừng khi gặp việc rủi ro [S10].
- Skill tự kích hoạt không phải lúc nào cũng chắc; gọi lệnh khi việc quan trọng [S20].

## Lưu ý

- **Phạm vi đọc.** Bản clone ở commit `702dac3bb2282d8c88c003acb15070e21331cd08` (22/12/2026). Đọc README, một số skill, lệnh, hook và tài liệu đánh giá trong danh sách nguồn; nhiều skill chỉ đọc tên và đếm.
- **Chưa chạy.** Người viết không cài, không chạy hook, lệnh hay bài đánh giá nào.
- **Lệnh đếm.** Số tệp: `git ls-files | wc -l`. Số từ: `cat skills/*/SKILL.md | wc -w`. Mục Rationalizations: `grep -c '^## Common Rationalizations' skills/*/SKILL.md`. Danh sách kiểm tra: `ls references`.
- **Số sao** lấy từ API GitHub ngày 24/12/2026 và đổi mỗi ngày [S26].
- **Gỡ cài đặt:** các tài liệu người viết đã đọc không hướng dẫn gỡ; hãy xem tài liệu plugin của công cụ bạn dùng.

## Nguồn tham khảo

- [S1] [Addy Osmani, README.md: tổng quan, lệnh, cài đặt, danh sách skill, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/README.md)
- [S2] [Addy Osmani, skills/using-agent-skills/SKILL.md: skill điều phối, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/using-agent-skills/SKILL.md)
- [S3] [Addy Osmani, skills/test-driven-development/SKILL.md: vòng kiểm thử trước, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/test-driven-development/SKILL.md)
- [S4] [Addy Osmani, skills/spec-driven-development/SKILL.md: viết yêu cầu trước khi viết mã, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/spec-driven-development/SKILL.md)
- [S5] [Addy Osmani, skills/planning-and-task-breakdown/SKILL.md: chia việc, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/planning-and-task-breakdown/SKILL.md)
- [S6] [Addy Osmani, skills/code-review-and-quality/SKILL.md: xem xét năm trục, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md)
- [S7] [Addy Osmani, skills/interview-me/SKILL.md: phỏng vấn từng câu, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/interview-me/SKILL.md)
- [S8] [Addy Osmani, skills/shipping-and-launch/SKILL.md: phát hành từng bậc, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/shipping-and-launch/SKILL.md)
- [S9] [Addy Osmani, skills/security-and-hardening/SKILL.md: ba mức ranh giới bảo mật, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/security-and-hardening/SKILL.md)
- [S10] [Addy Osmani, .claude/commands/build.md: một việc hoặc cả kế hoạch, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/build.md)
- [S11] [Addy Osmani, .claude/commands/spec.md: viết SPEC.md, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/spec.md)
- [S12] [Addy Osmani, .claude/commands/ship.md: ba persona song song, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/ship.md)
- [S13] [Addy Osmani, hooks/session-start.sh: nạp skill điều phối, plugin không tự gắn, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/session-start.sh)
- [S14] [Addy Osmani, hooks/sdd-cache-post.sh: lưu đệm tài liệu, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/sdd-cache-post.sh)
- [S15] [Addy Osmani, hooks/simplify-ignore.sh: che đoạn mã, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/simplify-ignore.sh)
- [S16] [Addy Osmani, agents/code-reviewer.md: vai người duyệt mã, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/code-reviewer.md)
- [S17] [Addy Osmani, hooks/SDD-CACHE.md: mô tả hook lưu đệm, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/SDD-CACHE.md)
- [S18] [Addy Osmani, .claude-plugin/plugin.json: khai báo plugin và phiên bản, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude-plugin/plugin.json)
- [S19] [Addy Osmani, docs/comparison.md: so sánh do dự án viết, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/comparison.md)
- [S20] [Addy Osmani, evals/README.md: ba tầng đánh giá, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/evals/README.md)
- [S21] [Addy Osmani, skills/browser-testing-with-devtools/SKILL.md: ranh giới an toàn trình duyệt, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/browser-testing-with-devtools/SKILL.md)
- [S22] [Addy Osmani, docs/getting-started.md: cách cài chung, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/getting-started.md)
- [S23] [Addy Osmani, docs/adoption-guide.md: đưa vào dự án mới hay cũ, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/adoption-guide.md)
- [S24] [Addy Osmani, LICENSE: giấy phép MIT, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/LICENSE)
- [S25] [Addy Osmani, references/definition-of-done.md: chuẩn hoàn thành chung, 2026](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/definition-of-done.md)
- [S26] [GitHub, siêu dữ liệu repo (API tìm kiếm): 126.569 sao, 13.160 fork, 24/12/2026, 2026](https://github.com/addyosmani/agent-skills)
