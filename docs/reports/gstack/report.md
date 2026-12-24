---
id: R21
title: gstack: bộ lệnh đóng vai cho trợ lý viết mã
topic: ky-thuat
date: 2026-12-24
---
# gstack: bộ lệnh đóng vai cho trợ lý viết mã

## Dành cho người mới

Phần này viết cho người đã dùng trợ lý viết mã và muốn nó làm việc có quy trình hơn: phản biện ý tưởng, xem lại thay đổi, thử trên trình duyệt, mở pull request. Lệnh và số liệu lấy từ tệp trong kho ở commit đã ghim [S1]; nhận định có ghi **suy luận** là của người viết. Người viết chưa cài, chưa chạy, chưa đo.

- **Là gì:** một bộ lệnh gạch chéo, mỗi lệnh đóng một vai, cho Claude Code, Codex CLI và vài trợ lý khác [S1].
- **Cái được:** review bắt lỗi trước khi gộp, lớp chặn lệnh phá hoại, pull request kèm bằng chứng kiểm tra [S1].
- **Cái mất:** tốn thêm token và tiền cho mỗi lượt review; bộ cài sửa cấu hình máy bạn [S1] [S4].
- **Chi phí:** mã theo giấy phép MIT, © 2026 Garry Tan [S2]; tiền mô hình bạn tự trả.

**Thử lần đầu**

1. Cần Git và Bun; trên Windows cần thêm Node.js [S1].
2. Cài theo README, hoặc tải kho về đọc `setup` trước rồi mới chạy (phần sau nói vì sao) [S1].
3. Chọn một thay đổi nhỏ trên nhánh riêng và gõ `/review` [S1].
4. Xem nó sửa gì, hỏi gì; kiểm lại bằng mắt và bằng bài test của bạn.

**Dấu hiệu đã chạy được:** bạn nhận được danh sách phát hiện, có mục đã tự sửa và mục hỏi lại. Người viết suy ra từ ví dụ trong README, chưa chạy.

## Tóm tắt

README đặt mục tiêu là giao mã do agent viết mà vẫn tin được: review bắt lỗi chặn, lớp canh lệnh phá hoại, pull request mang theo bằng chứng [S1]. Điểm đáng chú ý là dự án công bố cả những phép đo cho thấy chỗ thua, và nói đã xoá những kỹ năng không chứng minh được giá trị [S1].

Người viết đọc kho ở commit `149f572` ngày 24/12/2026.

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Bộ kỹ năng và công cụ cho trợ lý viết mã [S1] |
| Phiên bản | 1.114.1.0 [S7] |
| Giấy phép | MIT, © 2026 Garry Tan [S2] |
| Yêu cầu | Git, Bun; Node.js trên Windows [S1] |
| Tác giả | Garry Tan, theo README là chủ tịch kiêm CEO của Y Combinator [S1] |
| Quy mô | 5.982 tệp được git theo dõi (người viết đếm) |
| Độ phổ biến | 145.616 sao, 21.512 fork, đọc ngày 24/12/2026 [S8] |

Tên tuổi tác giả và số sao giải thích vì sao nhiều người biết; chúng không chứng minh công cụ hợp với dự án của bạn.

## Bốn lệnh để bắt đầu

README khuyên chỉ dùng bốn lệnh rồi dừng lại xem có hợp không [S1].

| Lệnh | Làm gì |
|---|---|
| `/review` | Đọc thay đổi tìm lỗi qua CI mà hỏng khi chạy thật, sửa lỗi hiển nhiên, hỏi phần còn lại |
| `/gstack-ship` | Chạy test, hội đồng review và kiểm tài liệu rồi mở pull request ghi rõ đã kiểm gì |
| `/qa` | Thử trang web, API hay công cụ, tái hiện lỗi, sửa nguyên nhân, thêm test khi được |
| `/office-hours` | Phản biện ý tưởng trước khi viết mã và viết tài liệu thiết kế |

Các kỹ năng khác nằm trong gói phải bật thêm. Bộ mặc định mười kỹ năng tải khoảng 1.819 token mô tả vào đầu mỗi phiên, theo dự án, ít hơn nhiều so với nạp cả sáu mươi bảy kỹ năng [S1].

## Một vòng làm việc trông thế nào

Ví dụ minh hoạ trong README [S1] đi từ ý tưởng tới pull request: `/office-hours` thách thức cách đặt vấn đề, `/autoplan` viết một kế hoạch và xin duyệt một lần, agent viết mã, `/review` sửa hai lỗi và hỏi về một lỗi tranh chấp, `/qa` mở trình duyệt thật, rồi `/gstack-ship` mở PR với số test tăng từ 42 lên 51. README ghi rõ đây là ví dụ rút gọn để minh hoạ.

Cái đáng học cho người mới là **các điểm dừng**: kế hoạch phải được bạn duyệt, lỗi rủi ro phải được bạn đồng ý, và kết quả kiểm tra nằm ngay trong PR. Nếu bạn bấm đồng ý mà không đọc, quy trình không còn bảo vệ bạn.

## Con số review và cách đọc

README nêu phép đo chính: trên 30 pull request của chính gstack được gài lỗi sẵn, ba lượt mỗi cái, hội đồng review của `/gstack-ship` bắt 71 trên 90, so với 38 trên 90 của một câu nhắc review đơn giản trên Claude Opus 5.5 [S1]. Chi phí mỗi lượt là 1,60 đô la so với 0,66.

README cũng báo phép đo trên một mô hình khác, GPT-6.2 Sol: 58 so với 46 trên 90, và khoảng tin cậy chạm số không, nghĩa là chưa phân biệt được [S1]. Ba điều cần nhớ khi đọc (**suy luận**):

- Lỗi được gài vào mã của chính dự án, có thể không giống lỗi trong mã của bạn.
- Đắt hơn khoảng 2,4 lần, nên lợi ích phải bù được tiền.
- Số này do dự án tự đo; kho số liệu công khai, nhưng người viết chưa chạy lại.

README còn báo một đợt đo của chính công cụ review trước đó, kèm lời cảnh báo rằng phần lớn lỗi mẫu lấy từ review nhà làm, tức có lợi thế sân nhà [S1]. Một dự án tự nêu điểm yếu của phép đo là điều hiếm; vẫn nên coi là số tham khảo.

## Đọc một phát hiện review ra sao

Đoạn này là **suy luận** của người viết, dành cho người mới. Một công cụ review có thể đúng, sai hoặc đúng nhưng không đáng sửa ngay. Trước khi đồng ý, hãy hỏi ba câu. Một: lỗi xảy ra với đầu vào hay trạng thái nào, có nói cụ thể không? Một phát hiện chỉ nói "có thể gây vấn đề" mà không nêu tình huống thì cần kiểm lại. Hai: mình có tái hiện được không, chẳng hạn bằng một bài test nhỏ chạy đỏ trước khi sửa và xanh sau khi sửa? Ba: bản sửa có đổi hành vi nào khác không?

README nói `/review` tự sửa những lỗi hiển nhiên và hỏi phần còn lại [S1]. Với người mới, phần "tự sửa" nên được đọc khác biệt như mọi thay đổi khác. Một bản sửa sai được gộp còn tệ hơn lỗi ban đầu, vì ai cũng nghĩ đã ổn.

Cũng đừng xem việc review không tìm ra gì là chứng nhận. Chính số đo của dự án cho thấy hội đồng review bỏ sót một phần lỗi gài [S1].

## Lớp chặn lệnh phá hoại

Một hook chạy trước mọi lệnh Bash hay PowerShell và hỏi hoặc chặn lệnh nguy hiểm; bật sẵn, tắt bằng `./setup --no-destructive-guard` [S4].

Trên bản phát lại 254.322 lệnh, dự án báo bắt được 930 trên 948 lệnh phá hoại và chặn nhầm hoặc hỏi ở 0,39% lệnh vô hại [S1]. Ngay cạnh con số có ba lời dè dặt của chính dự án: phép phát lại mang tính thăm dò, hầu hết lệnh phá hoại đến từ một bộ bài quản trị máy, và ở chế độ chạy không người thì câu hỏi xác nhận chỉ còn là cảnh báo, chỉ các lệnh bị chặn cứng mới dừng được.

Vì thế đừng coi đây là hộp cát (**suy luận**): 18 lệnh lọt qua trong bản phát lại là đủ để mất dữ liệu. Vẫn cần chạy trên máy tách biệt, có git, có sao lưu.

## Cài đặt: chuyện gì xảy ra trên máy bạn

README có mục dành cho agent: chỉ cần bảo agent cài từ đường dẫn kho, nó sẽ tải về và chạy `./setup` [S1]. Người viết **suy luận** rằng người mới nên tự đọc trước: để agent chạy bộ cài nghĩa là giao cho nó quyền chạy kịch bản chưa ai xem.

`./setup` đăng ký hook vào `~/.claude/settings.json` [S4]. Một số hook bật sẵn: canh lệnh phá hoại, đóng mốc thời gian khi phiên dừng; vài hook khác hỏi trước hoặc tắt sẵn. Hook chạy trên máy bạn mỗi phiên, nên coi nó là phần mềm bạn đã cài, không phải vài tệp chữ.

Có lệnh khám `gstack-doctor` và lệnh gỡ `gstack-uninstall`. Tài liệu gỡ cài nói chỉ xoá mục nó chứng minh được là do gstack đặt, và dừng lại nếu thư mục sắp xoá còn việc git chưa lưu [S6].

## Chế độ nhóm: ảnh hưởng tới đồng đội

Có lệnh bật chế độ nhóm: ghi vào `CLAUDE.md` và thư mục `.claude/` của dự án rồi commit, để đồng đội nhận gstack tự động; ở mức `required`, hook chặn kỹ năng nếu thiếu gstack, và mỗi phiên tự kiểm tra cập nhật [S4].

Đây là quyết định chung của cả nhóm chứ không phải của một người (**suy luận**). Ai mở dự án cũng bị ảnh hưởng, nên hãy bàn trước, đọc khác biệt của commit và biết cách quay lại.

## Dữ liệu đi đâu

README nói thống kê sử dụng **tắt trừ khi bạn chọn bật**; còn kiểm tra bản cập nhật và review bằng mô hình thứ hai **bật sẵn** [S1] [S3].

- Khi bật thống kê, mỗi lần chạy kỹ năng gửi tên kỹ năng, kết quả, thời lượng, phiên bản, hệ điều hành và một số nhãn; tài liệu nói không gửi mã, đường dẫn, tên kho, tên nhánh, câu lệnh hay thông báo lỗi [S3].
- Các bản cũ từng gửi đoạn thông báo lỗi; che giấu không hoàn hảo, có thể lọt mật khẩu viết trong câu. Muốn hết thì cập nhật hoặc tắt thống kê; dữ liệu đã gửi thì không xoá được bằng cách này [S3].
- **Review bằng mô hình thứ hai gửi mã** của bạn tới Codex hay Claude Code dưới tài khoản của bạn [S1]. Với mã công ty, hãy kiểm tra chính sách trước, hoặc tắt.

Chạy `gstack-config set telemetry off` để chắc chắn thống kê tắt [S3].

## Token, tiền và ngữ cảnh

Đoạn này giải thích cho người mới. Mỗi kỹ năng cài vào chiếm một ít chỗ ở đầu phiên, dù bạn chưa gọi nó, vì trợ lý cần biết nó tồn tại và khi nào dùng. README đo phần này: bộ mười kỹ năng mặc định khoảng 1.819 token, ít hơn nhiều so với nạp tất cả [S1].

Khi bạn thật sự gọi một kỹ năng, tệp chỉ dẫn đầy đủ mới được đọc, và những lượt review bằng nhiều vai tạo thêm nhiều lượt gọi mô hình. Đó là phần tốn tiền chính. Vì vậy cài ít trước, bật thêm khi thấy thiếu, và xem hoá đơn sau một tuần thì tốt hơn đoán.

Người viết **suy luận** thêm: nếu bạn đã có nhiều kỹ năng khác cài sẵn, hãy đếm cả chúng. Mỗi bộ thấy mình nhỏ, nhưng cộng lại có thể đẩy phiên sang mức phải tóm gọn lịch sử sớm, và khi đó trợ lý quên mất chi tiết bạn đã dặn.

## Một buổi thử an toàn

Đoạn này là **suy luận** của người viết.

1. Tạo một dự án nhỏ hoặc nhánh bỏ được, commit sạch trước.
2. Đọc `setup` và danh sách hook trước khi cài; ghi lại tệp cấu hình hiện tại.
3. Cài bộ mặc định, chưa bật gói thêm, chưa bật chế độ nhóm.
4. Gài hai lỗi bạn biết vào một thay đổi, chạy `/review`, đếm lỗi bắt được và báo động giả.
5. So với việc chỉ hỏi trợ lý "hãy review thay đổi này"; ghi tiền và thời gian hai cách.
6. Nếu không hơn rõ rệt, gỡ bằng lệnh gỡ và kiểm lại tệp cấu hình.

## Đóng vai có giúp gì

Đoạn này là **suy luận**, giải thích cho người mới. Một lệnh đóng vai thực chất là một tệp chỉ dẫn dài nói trợ lý nên hỏi gì, kiểm gì, dừng ở đâu. Lợi ích đến từ việc quy trình được viết sẵn và lặp lại được, không phải vì trợ lý thật sự thành người khác. Vì thế hai điều đáng làm: đọc tệp kỹ năng trước khi tin nó, và bỏ kỹ năng nào bạn không dùng, vì mỗi cái chiếm chỗ trong ngữ cảnh.

Một mẹo nhỏ cho lần thử đầu: ghi lại hai lỗi đã gài ở nơi trợ lý không đọc được, để kết quả không bị mớm sẵn. Nếu công cụ tìm ra cả hai và không báo động giả nhiều, đó là tín hiệu tốt; nếu chỉ tìm ra lỗi dễ, hãy nhớ điều đó khi tin vào chữ "đã review" trong PR.

## Với Superpowers và BMAD thì khác gì

Superpowers, BMAD Method và gstack đều đưa quy trình vào trợ lý. Theo tài liệu kho này, gstack nhấn vào vai cụ thể, trình duyệt thật và số đo review [S1]. Bài này không so hiệu quả giữa các bộ; repo đã có báo cáo riêng cho Superpowers, và chồng nhiều quy trình lên nhau dễ khiến trợ lý nhận chỉ dẫn mâu thuẫn (**suy luận**).

## Phản biện

- **Số do tác giả đo,** trên mã của chính dự án và một mô hình chính.
- **Tốc độ thay đổi cao:** phiên bản đã lên 1.114, hook và tên lệnh có thể đổi giữa các bản.
- **Chế độ tự cập nhật** khiến hành vi trên máy bạn thay đổi mà bạn không bấm gì, khi dùng chế độ nhóm [S4].
- **Đắt:** hội đồng review tốn nhiều lượt gọi mô hình hơn.
- **Phạm vi rộng:** gần sáu nghìn tệp, khó tự kiểm hết.
- **Sửa lỗi bảo mật chỉ có ở bản mới,** bản cũ không vá riêng [S5].

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử khi bạn hay gộp mã do agent viết mà thiếu review, có test để kiểm và chấp nhận trả thêm tiền cho an toàn. Ít đáng khi dự án rất nhỏ, ngân sách token hẹp, hay chính sách không cho gửi mã sang mô hình thứ hai. Người mới học nên dùng `/review` và đọc từng phát hiện hơn là để nó tự sửa.

## Điều cần nhớ

- Bốn lệnh đầu: `/office-hours`, `/review`, `/qa`, `/gstack-ship`.
- Hook canh lệnh giúp nhưng không phải hộp cát.
- Đọc bộ cài trước khi để agent tự chạy.
- Thống kê tắt sẵn; review mô hình thứ hai và kiểm cập nhật bật sẵn.
- Chế độ nhóm ảnh hưởng cả đội, hãy bàn trước.

## Lưu ý

Bài đọc tệp ở commit `149f57294bc0` (24/12/2026), không cài, không chạy, không đo, chưa mở kho số liệu `gstack-evals`. Không phải khuyến nghị cài đặt. Giấy phép MIT [S2]; số sao và fork lấy ngày 24/12/2026.

## Nguồn tham khảo

- [S1] [garrytan/gstack — README.md, 2026](https://github.com/garrytan/gstack/blob/149f57294bc0e7f7f0efbcbb49c72b40f3a10afe/README.md)
- [S2] [garrytan/gstack — LICENSE, 2026](https://github.com/garrytan/gstack/blob/149f57294bc0e7f7f0efbcbb49c72b40f3a10afe/LICENSE)
- [S3] [garrytan/gstack — docs/privacy.md, 2026](https://github.com/garrytan/gstack/blob/149f57294bc0e7f7f0efbcbb49c72b40f3a10afe/docs/privacy.md)
- [S4] [garrytan/gstack — docs/install.md, 2026](https://github.com/garrytan/gstack/blob/149f57294bc0e7f7f0efbcbb49c72b40f3a10afe/docs/install.md)
- [S5] [garrytan/gstack — SECURITY.md, 2026](https://github.com/garrytan/gstack/blob/149f57294bc0e7f7f0efbcbb49c72b40f3a10afe/SECURITY.md)
- [S6] [garrytan/gstack — docs/uninstall.md, 2026](https://github.com/garrytan/gstack/blob/149f57294bc0e7f7f0efbcbb49c72b40f3a10afe/docs/uninstall.md)
- [S7] [garrytan/gstack — VERSION, 2026](https://github.com/garrytan/gstack/blob/149f57294bc0e7f7f0efbcbb49c72b40f3a10afe/VERSION)
- [S8] [garrytan/gstack — GitHub API (145.616 sao, 21.512 fork ngày 24/12/2026), 2026](https://github.com/garrytan/gstack)
