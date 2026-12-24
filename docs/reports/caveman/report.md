---
id: R20
title: Caveman: cho agent nói ít và đọc ít hơn
topic: ky-thuat
date: 2026-12-24
---
# Caveman: cho agent nói ít và đọc ít hơn

## Dành cho người mới

Phần này viết cho người thấy trợ lý viết mã trả lời dài dòng và hoá đơn token tăng. Lệnh và số liệu lấy từ tệp trong kho ở commit đã ghim [S1]; nhận định có ghi **suy luận** là của người viết. Người viết chưa cài, chưa chạy, chưa đo.

- **Là gì:** ban đầu là một kỹ năng khiến trợ lý trả lời cụt gọn; nay thêm nhiều phần làm gọn thứ trợ lý đọc [S1].
- **Cái được:** chữ trả ra ít hơn, và theo dự án là chi phí phiên giảm khi đi qua proxy [S1].
- **Cái mất có thể:** có khi tốn thêm, và chính dự án viết ra điều đó [S4].
- **Chi phí:** toàn kho theo Apache 2.0 từ bản 3.0.0; dịch vụ đám mây là thương mại riêng [S5].

**Thử lần đầu**

1. Cách ít xâm lấn nhất là chỉ cài kỹ năng: `npx skills add JuliusBrussee/caveman -g` [S1].
2. Trong trợ lý gõ `/caveman`; muốn quay lại thì nói `stop caveman` [S1].
3. Hỏi vài câu quen, rồi so số token đầu ra với lúc chưa bật.
4. Gỡ bằng `npx skills remove JuliusBrussee/caveman -g` [S1].

**Dấu hiệu đã chạy được:** câu trả lời ngắn lại, còn mã, lệnh và thông báo lỗi giữ nguyên từng ký tự. Người viết suy ra từ tài liệu, chưa chạy.

## Tóm tắt

Khẩu hiệu của dự án là trợ lý nói ít đi mà mã vẫn chính xác [S1]. Kỹ năng gốc chỉ tác động vào **cách trả lời**; nó không nén đầu vào, tệp hay phần suy nghĩ của mô hình [S4]. Muốn giảm thứ trợ lý đọc thì phải dùng thành phần khác, chạy như một lớp đứng giữa.

Điều đáng học ở kho này là tài liệu tên “Honest Numbers”, ghi cả những trường hợp công cụ làm tốn hơn và khuyên tắt nó [S4]. Người viết đọc kho ở commit `95227c7` ngày 22/12/2026.

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Kỹ năng và bộ công cụ tiết kiệm token cho trợ lý viết mã [S1] |
| Phiên bản | 5.1.0 [S7] |
| Giấy phép | Apache 2.0, © 2026 Julius Brussee; các phiên bản trước 3.0.0 chia giấy phép [S2] [S5] |
| Yêu cầu | Bản đầy đủ cần Node.js 22.13 trở lên; kỹ năng cần Node.js 18 [S1] |
| Quy mô | 1.945 tệp được git theo dõi (người viết đếm) |
| Độ phổ biến | 128.549 sao và 7.526 fork, đọc ngày 24/12/2026 [S8] |

Tên và biểu tượng là nhãn hiệu của tác giả [S1]. Số sao chỉ nói độ phổ biến, không nói công cụ có hợp với việc của bạn.

## Hai việc khác nhau: nói ít và đọc ít

Người mới dễ gộp làm một. Kho tách rõ [S1] [S4].

**Nói ít** là một bộ quy tắc viết gửi vào ngữ cảnh: trả lời trước, mỗi câu một ý, không mở đầu xã giao, giữ nguyên mã và lệnh, không bao giờ bỏ các từ phủ định, số và đơn vị giữ chính xác. Với cảnh báo bảo mật hay hành động không đảo ngược được thì viết câu đầy đủ [S1].

**Đọc ít** là phần chạy trên máy bạn, làm gọn log, mã, khác biệt, JSON hay kết quả kiểm thử trước khi mô hình thấy, và gập phần kết quả cũ khi tính toán bộ đệm cho thấy có lợi [S1].

README còn có hai phần mới: **Auto** tự chọn mô hình và mức suy nghĩ, cần tài khoản; **Blocks** cho trợ lý giữ lại đoạn kịch bản đã viết để chạy lại [S1].

## Giọng cụt trông như thế nào

README đưa ví dụ một câu giải thích lỗi giao diện [S1]. Bản thường nói rằng thành phần vẽ lại vì có lẽ bạn đang tạo một tham chiếu đối tượng mới ở mỗi lượt vẽ, rồi giải thích vì sao phép so sánh nông coi đó là khác, và cuối cùng khuyên ghi nhớ đối tượng bằng `useMemo`. Bản cụt nói đúng ba ý: tham chiếu mới mỗi lượt nên vẽ lại, hãy bọc trong `useMemo`. Dự án nêu số token giảm từ 63 còn 20 cho ví dụ này.

Kho còn có hai mức gắt hơn, `/ultracave` cắt cả phần nối câu và `/megacave` chuyển sang chữ Hán cổ điển. Người viết **suy luận** rằng mức sau chỉ hợp khi người đọc hiểu được chữ đó; với người dùng tiếng Việt, câu trả lời không đọc được thì tiết kiệm không còn ý nghĩa.

Một ví dụ đẹp không nói được câu nào cũng ngắn như vậy. Ví dụ được chọn để minh hoạ, còn số trung vị trên mười câu hỏi mới gần thực tế hơn, và ngay cả nó cũng chỉ là một lần chạy [S4].

## Con số, và con số nói thẳng

Với kỹ năng trả lời ngắn, dự án đo trên mười câu hỏi lập trình [S1] [S4]:

| Chỉ dẫn | Token đầu ra |
|---|---:|
| Không có gì | 6.983 |
| “Answer concisely.” | 4.334 |
| `/caveman` | 4.119 |
| `/ultracave` | 2.693 |

Đây là bài học quan trọng nhất: chỉ cần dặn “trả lời ngắn gọn” đã giảm gần bốn phần mười. So với mức đó, `/caveman` cắt thêm có 3% ở trung vị, `/ultracave` 35% [S4]. Mẫu chỉ có mười câu, chạy một lần, đo độ dài chứ không đo chất lượng, trên bộ quy tắc cũ hơn bản hiện tại [S4].

Với phần đọc ít, README nêu chi phí phiên giảm 42,9% trên 32 bài việc, đạt cả 32, trong khi tổng token đầu vào giảm 16,3% [S1]. README giải thích chênh lệch: kết quả công cụ mới bị tính giá ghi bộ đệm cao hơn, nên làm gọn chúng tiết kiệm nhiều hơn tỷ lệ token. Đây là số của dự án, trên một mô hình và một cách đo; người viết chưa kiểm.

Nguồn bên ngoài mà dự án dẫn: JetBrains chạy 86 bài lập trình thật, đầu ra giảm 8,5% và không đo thấy giảm chất lượng [S1] [S4]. Người viết chưa mở bài gốc, chỉ đọc phần tóm lại trong kho.

## Đọc một hoá đơn token

Đoạn này giải thích cho người mới; phần chung là kiến thức nền, phần về công cụ có ghi nguồn.

Một lượt gọi mô hình thường có vài loại token, giá khác nhau. **Đầu vào mới** là phần chữ mô hình chưa thấy. **Ghi bộ đệm** là phần được cất lại để lần sau rẻ hơn, thường tính cao hơn đầu vào thường. **Đọc bộ đệm** là phần đã cất được dùng lại, rất rẻ. **Đầu ra** là chữ mô hình viết, thường đắt nhất trên mỗi token.

Vì vậy một công cụ có thể giảm số token mà tiền giảm ít, nếu phần giảm là thứ rẻ; hoặc ngược lại, giảm ít token mà tiền giảm nhiều, nếu đúng phần đắt. README giải thích mức giảm chi phí của mình theo lối này [S1]. Cũng vì thế, quy tắc trả lời ngắn chỉ chạm vào đầu ra: nếu đầu ra chỉ là một phần nhỏ trong tổng, như một phép đo bên ngoài mà tài liệu dẫn lại, thì hoá đơn gần như không đổi [S4].

Cách làm thực tế: mở trang thanh toán của nhà cung cấp, xem tỷ trọng từng loại trong một tuần bình thường, rồi mới chọn công cụ. Nếu đầu ra chiếm ít, hãy nhìn vào phần đọc; nếu đầu ra chiếm nhiều vì bạn hỏi đáp dài, kỹ năng nói ít, hay đơn giản một câu dặn, là chỗ đáng thử trước.

## Khi nào nó làm tốn hơn

Tài liệu của dự án liệt kê [S4].

- **Hỏi đáp cụt** sẵn: phần quy tắc thêm vào có thể lớn hơn phần đầu ra tiết kiệm được; một người dùng đã đo thấy lỗ.
- **Dịch vụ tính theo lượt yêu cầu,** như GitHub Copilot: câu ngắn hơn vẫn là một lượt, nên không bớt được đồng nào.
- **Quy tắc bị chèn lại, thử lại, hạch toán bộ đệm** có thể nuốt mất phần lợi; một lần so trên Cursor cho kết quả ngược, nhưng không tái lập được.
- **Hoá đơn của phiên agent** phần lớn là đầu vào và đọc lại bộ đệm, thứ mà quy tắc viết không chạm tới.

Quy tắc ngón tay cái của chính tài liệu: so tổng tiền nhà cung cấp tính trên cùng một việc, có và không có Caveman; nếu tốn hơn thì tắt cho loại việc đó [S4].

## Cài đặt: cân nhắc trước khi dán lệnh

README đưa nhiều đường cài [S1]. Đường chính là `npx @caveman-ai/cli@latest`, tự tìm các trợ lý và thông tin đăng nhập trên máy, cho xem thay đổi rồi chờ bạn bấm Enter; sau đó chạy `claude` bình thường cũng đi qua Caveman. Đường khác là tải kịch bản từ mạng rồi chạy thẳng bằng `curl ... | bash`, hoặc bằng PowerShell.

Người viết **suy luận**: chạy thẳng kịch bản từ mạng nghĩa là bạn tin nó trước khi đọc. Nên tải về, đọc, rồi mới chạy. Và vì bản đầy đủ can thiệp vào nhiều trợ lý cùng lúc, người mới nên bắt đầu từ riêng kỹ năng, hoặc plugin cho một trợ lý.

Dự án có lệnh xem trạng thái (`caveman status`) và tắt từng phần [S1]. Hãy nhớ lệnh đó trước khi bật, để khi trợ lý cư xử lạ bạn biết chỗ tắt.

## Dữ liệu đi đâu

README có mục quyền riêng tư nói khá cụ thể [S1] [S3].

- **Riêng kỹ năng** chạy tại máy, không gửi gì đi. Ngoại lệ: lệnh nén tệp ghi nhớ gửi nội dung tệp tới nhà cung cấp mô hình [S1] [S6].
- **Công cụ dòng lệnh gửi thống kê sử dụng theo mặc định:** lệnh đã chạy, số đếm token, mã cài đặt ngẫu nhiên, hệ điều hành và địa chỉ IP; không gửi câu lệnh, mã hay đường dẫn. Chính sách ghi IP xoá sau 90 ngày, sự kiện xoá sau 13 tháng [S3]. Tắt hẳn bằng `caveman telemetry off` hoặc `DO_NOT_TRACK=1`.
- **Auto, khi đã đăng nhập và chọn,** gửi lên Caveman Cloud câu yêu cầu mới nhất kèm những gì trợ lý đính theo, chẳng hạn tệp được nhắc tới, câu trước và phần cuối câu trả lời; gói miễn phí có thể giữ lại để cải thiện [S1]. Tắt bằng `caveman off routing`.
- **Mô hình chạy trên Caveman Cloud** thì toàn bộ yêu cầu đi qua dịch vụ đó [S1].

Với dự án công ty, điểm cần chú ý nhất là Auto: “câu yêu cầu kèm tệp đính” có thể chứa mã hay tài liệu nội bộ.

## Lớp đứng giữa và bản gốc

Phần đọc ít phải giữ bản gốc để mô hình xin lại. Tài liệu bảo mật nói rõ với thành phần middleware: bản gốc kết quả công cụ được lưu nguyên văn, hãy coi là nhạy cảm như chính đầu ra đó; với phiên bản chạy cũ, nó nằm dạng chữ thường và không tự xoá theo phiên [S3].

Người viết **suy luận** rằng cùng tinh thần ấy nên áp cho mọi kho đệm của công cụ: biết nó nằm ở đâu, ai đọc được, xoá thế nào.

## Nén tệp ghi nhớ: cái hay và cái phải giữ

Lệnh `/caveman-compress` viết lại tệp như `CLAUDE.md` thành lối cụt để mỗi phiên đỡ tốn. Bản nén **ghi đè** tệp gốc; bản đọc được được sao lưu ở thư mục dữ liệu riêng, không nằm cạnh tệp [S6]. Dự án đo trên năm tệp mẫu, đầu vào giảm trung bình 33,2%, và không khẳng định chất lượng tương đương [S4].

Trước khi dùng, hãy đưa tệp vào git để thấy khác biệt. Tệp chỉ dẫn điều khiển mọi phiên sau, nên một chữ “không” rơi mất có thể đảo nghĩa. Quy tắc của dự án nói không bao giờ bỏ từ phủ định [S1], nhưng đọc lại vẫn là việc của bạn.

## Một buổi đo thử

Đoạn này là **suy luận** của người viết.

1. Chọn năm câu hỏi bạn hay hỏi, ghi đáp án mong đợi.
2. Hỏi ba lần: không chỉ dẫn, chỉ dặn “trả lời ngắn gọn”, và bật `/caveman`.
3. Ghi token đầu ra **và** token đầu vào từ trang tính tiền hoặc log phiên.
4. Chấm đáp án có đúng, có thiếu cảnh báo quan trọng không.
5. Nếu `/caveman` không hơn hẳn câu dặn ngắn gọn, giữ câu dặn: nó không cần cài gì.

Cách này rẻ và trả lời đúng câu hỏi của bạn, không phải của bảng số.

## Với Headroom thì khác gì

Cả hai cùng nhắm vào chi phí token nhưng xuất phát khác nhau. Theo tài liệu hai kho, Headroom bắt đầu từ việc nén thứ agent đọc; Caveman bắt đầu từ cách agent nói rồi mở sang phần đọc [S1]. Người viết **suy luận** không nên chồng hai proxy lên nhau khi chưa đo từng cái, vì khi kết quả sai sẽ không biết lớp nào gây ra. Báo cáo này không so hiệu năng của hai công cụ.

## Phản biện

- **Số do dự án đo,** nhiều phép đo mẫu nhỏ, có phép đo dùng phiên bản quy tắc cũ.
- **Phần mới nhất chưa chín:** README ghi phép đo Auto mới chạy được một nửa và chênh lệch điểm chưa phân biệt được [S1].
- **Phạm vi phình to:** từ một kỹ năng thành bộ công cụ có proxy, dịch vụ đám mây và chọn mô hình. Mỗi phần thêm là thêm chỗ cần tin.
- **Một người duy trì** phần miễn phí, theo lời README [S1].
- **Giọng cụt có thể khó đọc** với người mới học; dự án nói sẽ viết đầy đủ khi người dùng bối rối [S1], nhưng đó là chỉ dẫn cho mô hình, không phải bảo đảm.

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử kỹ năng khi bạn thấy trợ lý nói vòng vo và bạn trả tiền theo token. Ít đáng khi bạn trả theo lượt, phiên ngắn, hay đang học và cần giải thích đầy đủ. Bản đầy đủ chỉ nên bật khi bạn chịu được một lớp trung gian, đã tắt phần thống kê không muốn gửi và đã đo trên việc của mình.

## Điều cần nhớ

- Kỹ năng gọn câu trả lời; nó không giảm đầu vào.
- Dặn “trả lời ngắn gọn” đã được phần lớn lợi ích.
- Tính theo lượt yêu cầu thì không tiết kiệm được.
- Công cụ dòng lệnh gửi thống kê theo mặc định; tắt bằng `caveman telemetry off`.
- Đo tổng tiền, tốn hơn thì tắt.

## Lưu ý

Bài đọc tệp ở commit `95227c7c981a` (22/12/2026), không cài, không chạy, không đo, và chưa mở các bài nghiên cứu bên ngoài mà kho dẫn. Không phải khuyến nghị cài đặt. Giấy phép Apache 2.0 [S2]; số sao và fork lấy ngày 24/12/2026.

## Nguồn tham khảo

- [S1] [JuliusBrussee/caveman — README.md, 2026](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/README.md)
- [S2] [JuliusBrussee/caveman — LICENSE, 2026](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/LICENSE)
- [S3] [JuliusBrussee/caveman — SECURITY.md, 2026](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/SECURITY.md)
- [S4] [JuliusBrussee/caveman — docs/HONEST-NUMBERS.md, 2026](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/docs/HONEST-NUMBERS.md)
- [S5] [JuliusBrussee/caveman — LICENSING.md, 2026](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/LICENSING.md)
- [S6] [JuliusBrussee/caveman — skills/caveman-compress/SKILL.md, 2026](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/skills/caveman-compress/SKILL.md)
- [S7] [JuliusBrussee/caveman — package.json, 2026](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/package.json)
- [S8] [JuliusBrussee/caveman — GitHub API (128.549 sao, 7.526 fork ngày 24/12/2026), 2026](https://github.com/JuliusBrussee/caveman)
