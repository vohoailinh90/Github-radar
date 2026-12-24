---
id: R22
title: BMad Method: quy trình agile cho agent viết mã
topic: ky-thuat
date: 2026-12-24
---
# BMad Method: quy trình agile cho agent viết mã

## Dành cho người mới

Phần này viết cho người thấy trợ lý viết mã tự bịa ra giả định rồi viết thành mã. Lệnh và thông tin lấy từ tài liệu trong kho ở commit đã ghim [S1]; nhận định có ghi **suy luận** là của người viết. Người viết chưa cài, chưa chạy.

- **Là gì:** một phương pháp làm phần mềm với agent, gồm các kỹ năng và các vai chuyên môn, buộc quyết định quan trọng phải nói ra và ghi lại [S1].
- **Cái được:** ngữ cảnh được giữ qua các phiên, việc nhỏ đi đường ngắn, việc lớn có kế hoạch [S1] [S6].
- **Cái mất:** thêm tài liệu phải đọc và duy trì; bản 7 đổi nhiều so với bản 6 [S5].
- **Chi phí:** mã theo giấy phép MIT [S2]; tên BMad là nhãn hiệu riêng [S3]; tiền mô hình tự trả.

**Thử lần đầu**

1. Cần một công cụ agent có kỹ năng, `uv`, Node.js 22 trở lên và Git [S8].
2. Trong một dự án thử, chạy `npx bmad-method` rồi chọn mô-đun và công cụ [S8].
3. Mở trợ lý và yêu cầu agent `bmad` chạy `bmad setup` [S1].
4. Giao một thay đổi nhỏ cho `bmad-agent-dev` và xem nó ghi lại quyết định thế nào [S1].

**Dấu hiệu đã chạy được:** dự án có thư mục `_bmad/` và agent trả lời được câu “tiếp theo làm gì”. Người viết suy ra từ tài liệu, chưa chạy.

## Tóm tắt

BMad nói thẳng điểm xuất phát: trợ lý giỏi viết mã nhưng hay biến giả định không nói ra thành mã [S1]. Cách chữa là tách bốn hoạt động là làm rõ, lập kế hoạch, xây và kiểm, rồi học và chỉnh, và lưu điều đã quyết vào một nơi để phiên sau đọc lại [S6].

Người viết đọc kho ở commit `2047f07` ngày 22/12/2026, bản phát hành 7.3.0 [S5].

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Phương pháp và bộ kỹ năng làm phần mềm với agent [S1] |
| Phiên bản | 7.3.0, phát hành 22/12/2026 [S5] |
| Giấy phép | MIT, © 2025 BMad Code, LLC [S2] |
| Nhãn hiệu | BMad và các tên liên quan không nằm trong giấy phép MIT [S3] |
| Cần | uv, Node.js 22+, Git, công cụ agent hỗ trợ kỹ năng [S8] |
| Quy mô | 1.303 tệp được git theo dõi (người viết đếm) |
| Độ phổ biến | 57.290 sao, 6.298 fork, đọc ngày 24/12/2026 [S9] |

Số sao chỉ nói độ phổ biến.

## Bốn hoạt động

Tài liệu nói bốn hoạt động không phải một dây chuyền bắt buộc [S6].

| Hoạt động | Câu hỏi | Kết thúc bằng |
|---|---|---|
| Làm rõ | Vì sao làm, có đáng không | Ý định rõ: điều gì phải đúng, điều gì giữ nguyên, điều gì ngoài phạm vi |
| Lập kế hoạch | Làm gì, thế nào, theo thứ tự nào | Yêu cầu trong phiếu việc và các câu chuyện sẵn sàng xây |
| Xây và kiểm | Có chạy đúng ý không | Mã đã xem lại, đã thử, đã commit, người đánh dấu xong |
| Học và chỉnh | Nên đổi gì | Epic được nhìn lại và đóng, thay đổi được đưa về kế hoạch |

Sửa nhỏ bắt đầu thẳng ở bước xây; ý tưởng thô bắt đầu ở bước làm rõ; thay đổi giữa chừng bắt đầu ở bước học và chỉnh. Phần lớn công việc không bao giờ chạm đủ mọi kỹ năng [S6].

## Vì sao ngữ cảnh mất giữa các phiên

Đoạn này là kiến thức nền cho người mới, không lấy từ kho. Một trợ lý không nhớ cuộc trò chuyện hôm qua trừ khi công cụ lưu lại và đưa vào phiên mới. Ngay trong một phiên, khi lịch sử quá dài, công cụ thường tóm gọn, và bản tóm hay giữ kết luận mà bỏ lý do. Lần sau trợ lý thấy “dùng thư viện A” nhưng không còn biết vì sao đã loại thư viện B, nên nó dễ đề xuất lại đúng thứ bạn đã bác.

Cách chữa phổ biến là ghi quyết định vào tệp nằm trong dự án: ngắn, có ngày, có lý do. Tệp đó đi cùng git, ai đọc cũng được, và trợ lý đọc được ở đầu phiên. BMad đẩy ý này xa hơn bằng cây phiếu việc và tài liệu kế hoạch [S6]. Người viết **suy luận** rằng ngay cả khi không dùng BMad, một tệp quyết định ngắn đã đáng làm. Cái giá là phải giữ nó đúng: tệp sai còn tệ hơn không có tệp, vì trợ lý tin nó.

## Các vai và phiếu việc

Mỗi vai là một nhân vật chuyên môn: Mary phân tích, John quản lý sản phẩm, Sofia sắp xếp epic và câu chuyện, Sally thiết kế trải nghiệm, Winston kiến trúc, Amelia viết mã [S6]. Người mới chỉ cần nhớ một cửa: agent `bmad`, hỏi nó nên chạy gì tiếp [S1].

Thuật ngữ then chốt [S6]:

- **Initiative:** khối việc lớn hướng tới một kết quả.
- **Epic:** một năng lực người dùng thấy được.
- **Story:** một hành vi trọn vẹn, kiểm được từ đầu đến cuối.
- **Ticket tree:** cây thư mục trong dự án chứa các phiếu và tài liệu kế hoạch.

Ý hay nhất ở đây (**suy luận**) là phiếu việc đóng vai đặc tả: phiên mới đọc cùng một đặc tả thay vì đoán lại từ cuộc trò chuyện cũ.

## Ví dụ: từ một yêu cầu mơ hồ

Đoạn này là **suy luận** minh hoạ, không lấy từ kho. Giả sử bạn nói: “làm chức năng nhập dữ liệu cho khách mới”. Cách làm trực tiếp, trợ lý viết ngay một trang tải tệp và tự chọn định dạng. Theo lối BMad, trước hết bạn làm rõ: khách nào, dữ liệu từ đâu, nhập sai thì sao, có cần hoàn tác không. Sau đó mới chia thành vài story, mỗi story kiểm được: tải tệp đúng định dạng, báo lỗi dòng hỏng, xem trước trước khi lưu. Mỗi quyết định nằm trong phiếu, nên khi tuần sau bạn mở phiên mới, trợ lý không phải đoán lại.

Công của cách này là viết và đọc tài liệu; lợi là ít làm sai từ đầu. Với một đoạn mã nhỏ, công đó không đáng.

## Đọc một phiếu story

Đoạn này là **suy luận**, hướng dẫn đọc. Trước khi để agent xây, hãy đọc phiếu và hỏi bốn điều. Một: có nói rõ người dùng làm gì và thấy gì không? Hai: có nói điều **không** được đổi không? Ba: có cách kiểm cụ thể, ví dụ lệnh test hay bước bấm trên giao diện không? Bốn: còn câu hỏi mở nào không?

Tài liệu về chạy tự động khuyên nhờ vai Sofia xem lại các story của epic trước khi để máy chạy không người, để truy vết, tệp liên quan và câu hỏi mở được giải quyết [S7]. Lời khuyên này đúng cả khi ngồi cùng: một phiếu mơ hồ thì review nhiều lượt đến đâu cũng chỉ kiểm được mã có khớp một đặc tả mơ hồ.

Với người mới, đọc phiếu còn là cách học: nó cho thấy một người làm sản phẩm chia vấn đề ra sao.

## Mức độ review

Bản 7.3 cho chọn mức review cho việc xây và cho review độc lập, mặc định `medium` [S5].

- `low`: kiểm mã và phụ thuộc trực tiếp.
- `medium`: dùng người review mới, không có ngữ cảnh cũ.
- `high`: Amelia chạy bốn lượt review độc lập, sửa lỗi đã xác nhận và quét lại.
- `none`: bỏ review tích hợp, vẫn chạy kiểm tra của kho; chỉ có ở Amelia.

Chọn mức theo rủi ro (**suy luận**): đổi chữ trên nút không cần bốn lượt, đổi phần tính tiền thì nên. Dự án có nói bản Amelia mới đạt đủ 75 kiểm tra hành vi và dùng ít token phiên chính nhất trong một phép so trên một mô hình [S5]; người viết chưa xem dữ liệu gốc và không dùng nó làm bảo đảm.

## Chạy không người canh

Chế độ `auto` làm một story rồi dừng, ghi tệp kết quả [S7]. Các hàng rào đáng chú ý trong tài liệu:

- Dừng nếu đang ở nhánh `main` hoặc `master` mà chưa được đồng ý, hoặc có thay đổi chưa commit bất ngờ ở tệp sắp sửa.
- Chỉ commit tại máy, **không bao giờ tự push**.
- Chạy lại kiểm tra sau lần sửa cuối, ghi rõ phần **chưa kiểm được**.
- Amelia **không bao giờ đánh dấu xong**; dừng ở trạng thái đã xây, người quyết định.

Tài liệu khuyên chạy không người cho các câu chuyện sau khi nền tảng đã có, còn câu chuyện đầu của epic, thay đổi kiến trúc rủi ro hay giao diện cần cảm quan thì nên ngồi cùng [S7].

Các hàng rào này là chỉ dẫn cho mô hình và kịch bản đi kèm (**suy luận**); đừng coi chúng là cô lập máy. Chạy không người vẫn nên ở máy hay container tách biệt.

## Cài đặt và cập nhật

Có ba đường: trình cài `npx bmad-method`, công cụ Skills CLI, hoặc chợ plugin của trợ lý [S8]. `npx` tải bản mới nhất từ npm mỗi lần, và tài liệu nói có thể ghim bản phát hành nếu cần [S1]. Phần điều phối `bmad-loop` cài thẳng từ kho git [S1], nên bạn nhận mã đang ở nhánh mặc định. Người viết **suy luận** rằng nhóm làm việc nên ghim phiên bản để mọi máy giống nhau.

Ai đang dùng bản 6 cần đọc kỹ: bản 7 đổi nhiều thứ, có lệnh chạy bản cũ `npx bmad-method@6 install` [S1], và bản 7.3 đánh dấu ngừng hai lệnh build, bỏ hai kỹ năng [S5].

## Tuỳ biến cho nhóm

README nói có thể chỉnh hành vi của vai, luật thường trực, quy trình và mẫu tài liệu theo dự án hoặc theo người trong `_bmad/custom/`, và giữ được khi cập nhật [S1]. Đây là điểm đáng giá cho nhóm: thay vì sửa thẳng kỹ năng rồi mất khi nâng cấp, thay đổi của bạn nằm riêng.

Người viết **suy luận** thêm: coi thư mục đó như mã, đưa vào git và review. Một dòng luật sai sẽ lặng lẽ áp cho mọi phiên của cả nhóm. Ghi lý do cạnh mỗi luật để người sau biết có còn cần không.

## Với gstack và Superpowers thì khác gì

Cả ba đưa quy trình vào trợ lý. BMad nhấn vào kế hoạch kiểu agile và tài liệu sống; theo tài liệu của gstack, gstack nhấn vào vai lệnh cụ thể và số đo review. Bài này không so hiệu quả. Đừng cài chồng cả ba rồi mong chúng hoà hợp (**suy luận**): mỗi bộ có luật riêng về lúc dừng và hỏi.

## Cái giá: thời gian đọc và token

Đoạn này là **suy luận** của người viết. Mỗi bước thêm vào quy trình tốn hai thứ. Thứ nhất là thời gian của bạn: đọc phiếu, trả lời câu hỏi, xem tệp kết quả. Thứ hai là token: mỗi vai đọc lại tài liệu, mỗi lượt review mới là thêm nhiều lượt gọi mô hình, mức `high` tốn nhất. Không có con số chung cho mọi dự án, và người viết không đo.

Cách ước lượng thực tế: ghi lại một tuần dùng thử gồm tổng tiền mô hình, số giờ bạn dành đọc và duyệt, và số lỗi bạn phát hiện trước khi gộp. Rồi so với một tuần làm như cũ trên việc tương tự. Nếu lỗi giảm và tiền tăng vừa phải, giữ lại cho loại việc đó. Nếu chỉ thấy giấy tờ tăng, hãy bỏ bớt bước, hoặc chỉ dùng phần làm rõ, vốn thường rẻ và hữu ích nhất. Tự đặt giới hạn trước, ví dụ số tiền tối đa một tuần, để việc thử không trôi thành chi phí mặc định.

Đừng quên chi phí ẩn khi nâng cấp: mỗi lần bản lớn đổi, cả nhóm phải đọc ghi chú phát hành, sửa luật riêng và kiểm lại quy trình. Bản 7.3 vừa đánh dấu ngừng hai lệnh build và bỏ hai kỹ năng [S5], nên đây không phải chuyện giả định.

Một mẹo cho người mới: giữ sẵn một trang ghi chú ba cột, gồm việc đã giao, giả định agent hỏi được và giả định nó tự quyết mà bạn chỉ phát hiện sau. Cột cuối cùng là thước đo trung thực nhất cho câu hỏi quy trình có giúp gì không, vì nó đo đúng thứ phương pháp hứa sửa. Nếu cột đó ngắn dần qua vài tuần, việc viết phiếu đang trả công.

## Một buổi thử

Đoạn này là **suy luận**.

1. Tạo nhánh mới trong một dự án nhỏ, commit sạch.
2. Cài chỉ Core Tools và BMad Method.
3. Chọn một thay đổi vừa phải, có cách kiểm rõ.
4. Để `bmad-agent-dev` làm, đọc phiếu và tệp kết quả.
5. Đối chiếu: các giả định có được hỏi không, có test nào chạy không.
6. So thời gian đọc tài liệu với thời gian tiết kiệm được.

Nếu đọc giấy lâu hơn sửa mã, việc đó quá nhỏ cho phương pháp này.

## Phản biện

- **Nhiều giấy tờ** có thể lỗi thời nhanh nếu không ai dọn.
- **Đổi phiên bản mạnh:** người theo hướng dẫn cũ sẽ gặp lệnh không còn đúng.
- **Số đo do dự án công bố,** chưa được người viết kiểm.
- **Vai nhân vật** là tệp chỉ dẫn, không phải chuyên gia thật; người vẫn chịu trách nhiệm quyết định.
- **Bản sửa bảo mật chỉ cho bản mới nhất** [S4].

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử khi dự án kéo dài nhiều tuần, nhiều phiên hay nhiều người, và lỗi từ giả định sai là đắt. Ít đáng khi là script dùng một lần, thử nghiệm vội, hay bạn chưa biết mình muốn gì và chỉ cần thử nghiệm. Người học lập trình nên dùng phần làm rõ để tập đặt câu hỏi, không nên giao cả quy trình.

## Điều cần nhớ

- Mục tiêu là làm giả định lộ ra trước khi thành mã.
- Việc nhỏ đi đường ngắn, đừng làm lễ nghi.
- Mức review chọn theo rủi ro.
- Chạy không người không tự push, và không đánh dấu xong.
- Bản 7 khác bản 6; dùng tài liệu đúng phiên bản.

## Lưu ý

Bài đọc tệp ở commit `2047f07bc848` (22/12/2026), không cài, không chạy. Không phải khuyến nghị cài đặt. Giấy phép MIT [S2]; tên và logo BMad có quy định nhãn hiệu riêng [S3]. Số sao và fork lấy ngày 24/12/2026.

## Nguồn tham khảo

- [S1] [bmad-code-org/BMAD-METHOD — README.md, 2026](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/README.md)
- [S2] [bmad-code-org/BMAD-METHOD — LICENSE, 2026](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/LICENSE)
- [S3] [bmad-code-org/BMAD-METHOD — TRADEMARK.md, 2026](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/TRADEMARK.md)
- [S4] [bmad-code-org/BMAD-METHOD — SECURITY.md, 2026](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/SECURITY.md)
- [S5] [bmad-code-org/BMAD-METHOD — CHANGELOG.md, 2026](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/CHANGELOG.md)
- [S6] [bmad-code-org/BMAD-METHOD — docs/start/how-bmad-works.md, 2026](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/start/how-bmad-works.md)
- [S7] [bmad-code-org/BMAD-METHOD — docs/build/autonomous-development-loops.md, 2026](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/build/autonomous-development-loops.md)
- [S8] [bmad-code-org/BMAD-METHOD — docs/start/install-bmad.md, 2026](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/start/install-bmad.md)
- [S9] [bmad-code-org/BMAD-METHOD — GitHub API (57.290 sao, 6.298 fork ngày 24/12/2026), 2026](https://github.com/bmad-code-org/BMAD-METHOD)
