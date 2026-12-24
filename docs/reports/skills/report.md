---
id: R32
title: anthropics/skills: thư viện kỹ năng mẫu cho Claude
topic: ky-thuat
date: 2026-12-24
---
# anthropics/skills: thư viện kỹ năng mẫu cho Claude

## Dành cho người mới

**Kho này là gì, nói gọn:** một tập thư mục, mỗi thư mục dạy Claude cách làm một loại việc, ví dụ tạo file Word, xử lý PDF hay kiểm thử trang web. Kho do Anthropic, công ty làm Claude, công bố [S1].

**Vài từ dùng trong bài** (giải thích của người viết):

- **Agent** hay trợ lý AI: phần mềm trò chuyện được, có thể tự làm một số việc như đọc tệp hay chạy lệnh.
- **Kỹ năng** (skill): một thư mục gồm chỉ dẫn, có khi kèm đoạn mã và tài liệu, để Claude nạp khi cần [S1].
- **`SKILL.md`**: tệp chữ chính trong mỗi kỹ năng, ghi lời dặn cho Claude.
- **Kho**: thư mục dự án công khai trên GitHub. **README**: trang giới thiệu của kho.
- **Plugin**: gói cài thêm vào Claude Code. **Chợ plugin** (marketplace): danh sách gói để chọn cài.
- **Giấy phép**: văn bản nói bạn được dùng, sửa, chia sẻ ra sao.

- **Là gì:** kỹ năng mẫu, bản đặc tả và khuôn mẫu để tự viết kỹ năng [S1].
- **Cho ai:** người muốn Claude làm một việc lặp lại cho đúng cách, hoặc muốn học cách viết kỹ năng [S1].
- **Không phải:** một ứng dụng riêng, và không phải lời hứa rằng Claude ở mọi nơi sẽ làm giống hệt [S1].

Bài đọc tệp ở bản ngày 22/12/2026; chỗ ghi **suy luận** là của người viết. Người viết chưa cài và chưa chạy kỹ năng nào.

Vì sao nên quan tâm? Khi nhờ trợ lý làm cùng một việc nhiều lần, bạn thường phải dặn lại: dùng mẫu nào, viết kiểu gì, kiểm cái gì. Kỹ năng là cách viết những lời dặn ấy một lần để dùng lại. Đó là lý do nhiều người tìm đến kho này: không chỉ để cài, mà để xem một lời dặn tốt trông thế nào.

Trước khi đọc tiếp, hãy tách ba thứ: **Claude** là trợ lý; **kỹ năng** là tài liệu hướng dẫn cho trợ lý; **tệp kết quả** là thứ bạn nhận được và phải kiểm. Kỹ năng không làm thay bạn phần quyết định đúng sai.

## Tóm tắt

README nói kỹ năng là các thư mục chỉ dẫn mà Claude tự nạp để làm tốt hơn một việc chuyên biệt [S1]. Kho chia làm bốn nhóm: sáng tạo và thiết kế, phát triển và kỹ thuật, doanh nghiệp và giao tiếp, và xử lý tài liệu [S1]. Điểm đáng giá nhất theo **suy luận** của người viết không phải là cài cả kho, mà là mở một tệp `SKILL.md` ra đọc để biết người làm Claude hướng dẫn nó ra sao, rồi viết kỹ năng cho việc của mình.

Kỹ năng không dạy thêm kiến thức cho mô hình. Nó là văn bản Claude đọc lúc làm việc, nên bạn mở ra xem và sửa được, và cũng phải chịu trách nhiệm nếu lời dặn sai.

## Thử lần đầu

Cách dễ nhất không cần gõ lệnh: theo README, các kỹ năng mẫu này đã có sẵn cho gói trả phí trên Claude.ai [S1].

1. Đăng nhập Claude.ai bằng gói trả phí.
2. Xem hướng dẫn “Using skills in Claude” của Anthropic để bật kỹ năng nếu cần [S1].
3. Gửi một yêu cầu nhỏ có đầu ra kiểm được, ví dụ: “Tạo một bảng tính ba cột: việc, hạn, người phụ trách, với ba dòng ví dụ.”
4. Mở tệp nhận được và kiểm từng ô.

**Dấu hiệu thành công:** bạn nhận được tệp mở được và đúng cột đã nêu. **Suy luận:** Claude có thể tự dùng kỹ năng mà không báo to; điều bạn kiểm được là tệp ra.

Với người dùng Claude Code, gõ trong Claude Code: `/plugin marketplace add anthropics/skills`, rồi `/plugin install document-skills@anthropic-agent-skills` [S1]. Gói này gồm Excel, Word, PowerPoint và PDF [S2].

Nếu không thấy tệp, hãy hỏi thẳng Claude: bạn đã tạo tệp chưa, và tải ở đâu. Đừng gửi dữ liệu thật hay riêng tư trong lần thử đầu; dùng dữ liệu bịa ra cho an toàn.

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Kỹ năng mẫu cho Claude [S1] |
| Số thư mục kỹ năng | 19 ở bản đọc (người viết đếm) [S3] |
| Giấy phép | Mỗi kỹ năng có tệp `LICENSE.txt` riêng; kho không có tệp giấy phép chung ở gốc [S4] |
| Phổ biến | 211.594 sao, 24.682 fork, ngày 24/12/2026 [S9] |
| Đặc tả | Nằm ở agentskills.io [S5] |

Số sao cho biết nhiều người quan tâm, không cho biết kỹ năng nào làm tốt việc của bạn.

## Bên trong kho có gì

README xếp kỹ năng thành bốn nhóm theo chủ đề; còn để cài vào Claude Code, kho đóng thành năm gói. Đây là hai cách chia khác nhau.

Theo tệp chợ plugin, kho chia thành năm gói [S2]:

- **document-skills:** Excel, Word, PowerPoint, PDF.
- **example-skills:** mười hai kỹ năng ví dụ, gồm nghệ thuật thuật toán, thiết kế giao diện, viết tài liệu cùng nhau, dựng máy chủ kết nối công cụ (MCP), tạo kỹ năng, ảnh động cho Slack, kiểm thử trang web.
- **claude-api:** tài liệu về cách gọi Claude từ chương trình.
- **academy-guide:** gợi ý khoá học và bài hướng dẫn của Anthropic.
- **discernment-nudge:** sau một câu trả lời đáng kể, gợi ý vài câu hỏi để bạn tự kiểm lại.

Ngoài ra có thư mục `spec` (nay chỉ dẫn sang trang đặc tả bên ngoài) và `template` (khuôn mẫu trống) [S5] [S6].

Kỹ năng cuối đáng chú ý cho người dùng phổ thông: tệp của nó nhắm vào việc khuyến khích kiểm số liệu, lập luận và bối cảnh còn thiếu trước khi hành động, tối đa một lần mỗi cuộc trò chuyện [S7]. Đó là ý hay để bắt chước, dù bạn không cài.

Vài kỹ năng đáng đọc đầu tiên, theo **suy luận** của người viết, vì gần việc hằng ngày: `doc-coauthoring` (viết tài liệu cùng nhau), `internal-comms` (thông báo nội bộ), `brand-guidelines` (giữ màu và phông chữ thương hiệu, ở bản mẫu là của Anthropic) và `skill-creator` (giúp tạo kỹ năng mới) [S3]. Người không viết chương trình có thể bỏ qua các kỹ năng về kết nối công cụ và kiểm thử web.

## Một kỹ năng trông ra sao

Khuôn mẫu rất ngắn: phần đầu có hai dòng bắt buộc là tên và mô tả, rồi đến phần chỉ dẫn [S1] [S6]:

- **name:** tên viết thường, nối bằng gạch ngang.
- **description:** kỹ năng làm gì và khi nào dùng.
- **Phần còn lại:** các bước, ví dụ, điều cần tránh.

Kỹ năng skill-creator nhấn rằng mô tả là thứ quyết định khi nào Claude gọi kỹ năng, nên phải ghi rõ cả việc làm và tình huống dùng [S8]. Cũng theo đó, chỉ dẫn chia ba lớp: Claude luôn thấy tên và mô tả; chỉ đọc phần thân khi việc khớp; tài liệu kèm chỉ mở khi cần [S8]. Cách chia này giữ cho cuộc trò chuyện không bị nhét đầy.

Một ví dụ về mô tả tốt và chưa tốt (người viết đặt ra). Chưa tốt: “Kỹ năng về email”. Trợ lý không biết khi nào nên dùng. Tốt hơn: “Soạn email trả lời khách phàn nàn về giao hàng trễ: xin lỗi, nêu nguyên nhân nếu biết, đưa ngày giao mới; không hứa bồi thường khi chưa được duyệt.” Câu sau nói được việc làm, tình huống và giới hạn. Kỹ năng skill-creator còn khuyên viết mô tả hơi chủ động, vì trợ lý có xu hướng ít gọi kỹ năng hơn mức nên [S8].

Sau khi viết xong, giao cho một đồng nghiệp đọc. Nếu họ không hiểu phải làm gì, Claude cũng dễ hiểu sai.

Một số kỹ năng trong kho giả định chạy đoạn mã hay dùng thư viện, ví dụ kỹ năng trình chiếu nhắc tới thư viện tạo tệp và công cụ đổi sang PDF [S13]. Nếu bạn chỉ dùng trên web, phần đó do môi trường lo; nếu chạy trên máy riêng, bạn có thể phải cài thêm. Không cần hiểu hết mã để học cách kỹ năng được viết.

## Viết kỹ năng đầu tiên của bạn

Phần này là **suy luận** của người viết, dựa trên khuôn mẫu [S6] [S8].

1. Chọn một việc bạn làm ít nhất mỗi tuần, ví dụ soạn biên bản họp theo mẫu công ty.
2. Viết mô tả như nói với đồng nghiệp: “Dùng khi cần biến ghi chép họp thành biên bản theo mẫu có quyết định, người phụ trách, hạn.”
3. Ghi các bước, kèm một ví dụ đúng và một lỗi hay gặp.
4. Thử với ba bản ghi chép thật đã bỏ thông tin riêng tư.
5. Sửa chỗ Claude làm sai, rồi thử lại.

Đừng đưa mật khẩu, khoá hay dữ liệu khách hàng vào tệp kỹ năng. Đó là văn bản sẽ được đọc nhiều lần và dễ bị chia sẻ.

Đừng tối ưu quá sớm. Ba tệp thử là đủ để thấy chỗ sai lặp lại. Mỗi lần sửa một chỗ, ghi lại vì sao, để sau này không xoá mất một lời dặn có lý do. Khi kỹ năng dài quá, tách phần ít dùng sang tệp kèm, đúng cách chia ba lớp ở trên.

## Một ví dụ: yêu cầu mơ hồ và yêu cầu rõ

Người viết đặt ra ví dụ này, không phải kết quả chạy thật. Yêu cầu mơ hồ: “làm slide về doanh số”. Claude phải tự đoán người xem, số trang, dữ liệu nào đúng. Yêu cầu rõ: “Từ tệp doanh số quý này, làm năm trang cho trưởng nhóm: tổng quan, ba khu vực, việc cần làm; chỉ dùng số trong tệp; trang nào thiếu số thì ghi là thiếu.” Dù có kỹ năng, bạn vẫn phải nói đích đến. Khi nhận kết quả, đối chiếu vài con số với tệp gốc.

Kỹ năng và lời yêu cầu bổ sung cho nhau: kỹ năng giữ cách làm cố định, còn lời yêu cầu nói việc của lần này, như số trang, người đọc và hạn. Nếu lần nào cũng phải viết một đoạn dài giống nhau, đó là dấu hiệu đoạn đó nên thành kỹ năng.

## Giấy phép đã đổi

Đây là chỗ dễ nhầm. **Mã nguồn mở** nghĩa là bạn được dùng, sửa, chia sẻ theo điều kiện của giấy phép (ở đây là Apache 2.0, tên một giấy phép). **Bảo lưu mọi quyền** nghĩa là xem được, nhưng không mặc nhiên được dùng lại. Một bản cũ của README (mã dbd4588) ghi bốn kỹ năng tài liệu `docx`, `pdf`, `pptx`, `xlsx` là **mã công khai để xem, không phải mã nguồn mở**, và tệp giấy phép khi ấy bảo lưu mọi quyền, dùng theo điều khoản dịch vụ của Anthropic [S10] [S11]. Ở bản đọc hôm nay, README nói chúng cũng là mã nguồn mở theo Apache 2.0, và các tệp `LICENSE.txt` của cả mười chín kỹ năng đều mở đầu bằng Apache [S1] [S4].

Phần này là **suy luận**, không phải tư vấn pháp lý: giấy phép của một bản đã tải trước đó có thể khác bản hôm nay. Trước khi đưa vào sản phẩm, ghi lại bạn lấy bản nào, đọc `LICENSE.txt` của từng kỹ năng dùng tới, và xem `THIRD_PARTY_NOTICES.md` cho các thành phần của bên khác [S12]. Kho không có tệp giấy phép chung ở gốc, nên đừng giả định một giấy phép cho tất cả [S4].

Đây cũng là bài học cho mọi kho: đừng dựa vào trí nhớ hoặc một bài viết cũ về giấy phép, kể cả bài viết trong chính kho này. Một bài viết trước đây ghi theo bản cũ rằng bốn kỹ năng tài liệu không phải mã nguồn mở; nay đã khác [S10] [S1].

## Phản biện

- **Chỉ để minh hoạ:** README dặn các kỹ năng là ví dụ cho mục đích trình diễn và học; cách Claude làm thật có thể khác, hãy thử kỹ trước khi dựa vào cho việc quan trọng [S1].
- **Kỹ năng là chỉ dẫn cho máy chạy:** một số kỹ năng kèm đoạn mã mà trợ lý có thể chạy [S1]. Cài kỹ năng của người lạ cũng giống cho họ một phần quyền trên máy bạn; đọc trước khi cài.
- **Môi trường khác nhau:** nhiều chỉ dẫn giả định có sẵn thư viện hay chương trình như LibreOffice; máy bạn thiếu thì phải cài hoặc việc sẽ lỗi [S13].
- **Không thay được kiểm tra:** tệp đẹp vẫn có thể sai số.

Cũng nên nhớ rằng kết quả phụ thuộc vào nơi bạn dùng. Trên Claude.ai, Claude Code hay qua API, môi trường và quyền hạn khác nhau, nên một kỹ năng chạy tốt ở nơi này có thể thiếu chương trình ở nơi khác [S1]. Khi chuyển nơi, chạy lại một ví dụ nhỏ.

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng dùng khi bạn lặp lại một loại việc, muốn đầu ra theo khuôn, hoặc muốn học viết kỹ năng. Không cần nếu bạn chỉ hỏi đáp lẻ. Đừng cài tất cả chỉ vì nhiều sao: mỗi kỹ năng thêm một mô tả cho trợ lý phải cân nhắc, và một kỹ năng bạn chưa đọc là một chỉ dẫn bạn chưa kiểm.

Một cách thử công bằng (suy luận): làm cùng một việc hai lần, một lần không kỹ năng và một lần có, rồi so số lỗi và số lần phải sửa. Nếu không khác gì thì kỹ năng đó chưa đáng giữ.

Khi chia sẻ kỹ năng cho cả nhóm, ghi ai chịu trách nhiệm cập nhật. Quy trình đổi mà kỹ năng không đổi thì trợ lý vẫn làm theo cách cũ, và mọi người tin rằng nó đúng vì trông gọn gàng. Một dòng ngày cập nhật ở đầu tệp giúp phát hiện việc đó sớm.

## Điều cần nhớ

- Kỹ năng là thư mục có `SKILL.md`; nạp khi cần.
- Đọc một kỹ năng là cách học nhanh nhất để viết kỹ năng của mình.
- Giấy phép nằm ở từng kỹ năng và đã đổi theo thời gian.
- Kiểm kết quả trước khi dùng.

Nếu chỉ nhớ một điều: kỹ năng làm cho trợ lý làm việc theo cách bạn muốn một cách lặp lại được, nhưng không làm cho kết quả tự đúng. Người đọc lại vẫn là bạn.

## Lưu ý

Bài đọc tệp, không cài, không chạy. Số sao và fork lấy ngày 24/12/2026 và sẽ đổi. Bài không phải tư vấn pháp lý. Lệnh có thể thay đổi; nếu không chạy, xem README bản mới nhất.

## Nguồn tham khảo

- [S1] [anthropics/skills — README.md, 2026](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/README.md)
- [S2] [anthropics/skills — .claude-plugin/marketplace.json, 2026](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/.claude-plugin/marketplace.json)
- [S3] [anthropics/skills — skills, 2026](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills)
- [S4] [anthropics/skills — skills/docx/LICENSE.txt, 2026](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/docx/LICENSE.txt)
- [S5] [anthropics/skills — spec/agent-skills-spec.md, 2026](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/spec/agent-skills-spec.md)
- [S6] [anthropics/skills — template/SKILL.md, 2026](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/template/SKILL.md)
- [S7] [anthropics/skills — skills/discernment-nudge/SKILL.md, 2026](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/discernment-nudge/SKILL.md)
- [S8] [anthropics/skills — skills/skill-creator/SKILL.md, 2026](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator/SKILL.md)
- [S9] [anthropics/skills — GitHub API (211.594 sao, 24.682 fork, ngày 24/12/2026), 2026](https://github.com/anthropics/skills)
- [S10] [anthropics/skills — README.md (bản cũ dbd4588), 2026](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/README.md)
- [S11] [anthropics/skills — skills/docx/LICENSE.txt (bản cũ dbd4588), 2026](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/docx/LICENSE.txt)
- [S12] [anthropics/skills — THIRD_PARTY_NOTICES.md, 2026](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/THIRD_PARTY_NOTICES.md)
- [S13] [anthropics/skills — skills/pptx/SKILL.md, 2026](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/pptx/SKILL.md)
