---
id: R19
title: Headroom: nén thứ agent đọc trước khi gửi đi
topic: ky-thuat
date: 2026-12-24
---
# Headroom: nén thứ agent đọc trước khi gửi đi

## Dành cho người mới

Phần này viết cho người thấy hoá đơn mô hình tăng vì trợ lý đọc quá nhiều chữ. Lệnh và số liệu lấy từ tài liệu trong kho ở commit đã ghim [S1]; nhận định có ghi **suy luận** là của người viết. Người viết chưa cài, chưa chạy, chưa đo.

- **Là gì:** một lớp đứng giữa ứng dụng hay trợ lý của bạn và nhà cung cấp mô hình, làm gọn kết quả công cụ, log và dữ liệu trước khi gửi đi [S1].
- **Cái được:** ít token đầu vào hơn. Mức giảm tuỳ loại dữ liệu [S1] [S3].
- **Chỗ cần cẩn thận:** ở chế độ proxy, lưu lượng và khoá đăng nhập đi qua nó [S4].
- **Chi phí:** mã theo giấy phép Apache 2.0 [S2].

**Thử lần đầu**

1. Cài: `uv tool install --python 3.13 "headroom-ai[all]"` [S1].
2. Bọc một trợ lý: `headroom wrap claude`; muốn gỡ thì `headroom unwrap claude` [S1].
3. Trước khi dùng thật, đặt `HEADROOM_BEACON=off` nếu không muốn gửi thống kê [S1].
4. Chạy `headroom doctor` rồi `headroom perf` để xem có thực sự đi qua proxy và tiết kiệm được bao nhiêu [S1].

**Dấu hiệu đã chạy được:** bảng theo dõi cho thấy số token trước và sau. Người viết suy ra từ tài liệu, chưa chạy.

## Tóm tắt

Trợ lý viết mã nạp vào mô hình rất nhiều thứ lặp: mảng JSON, dòng log, danh sách tệp. Headroom nhận dạng loại nội dung rồi chọn bộ nén cho loại đó, giữ bản gốc trên máy để mô hình xin lại khi cần [S1].

Con số quảng bá cao nhất chỉ đúng với dữ liệu rất lặp. Tài liệu về giới hạn nói thẳng: mã nguồn phần lớn đi qua nguyên vẹn [S3]. Người viết đọc kho ở commit `28b0393` ngày 22/12/2026.

## Hồ sơ nhanh

| Mục | Nội dung |
|---|---|
| Là gì | Lớp nén ngữ cảnh cho agent và ứng dụng gọi mô hình [S1] |
| Phiên bản | 0.46.0 [S6] |
| Giấy phép | Apache 2.0, © 2025 Headroom Contributors [S2] [S5] |
| Công nghệ | Python, Rust, SDK TypeScript [S1] |
| Quy mô | 3.080 tệp được git theo dõi (người viết đếm) |
| Độ phổ biến | 82.538 sao và 6.556 fork, đọc ngày 24/12/2026 [S7] |

Số sao chỉ nói về độ phổ biến.

## Token là gì và vì sao nó tốn tiền

Phần này giải thích cho người mới, không lấy từ kho; đây là kiến thức nền chung và cách hiểu của người viết.

Mô hình ngôn ngữ không đọc theo từ mà theo **token**, những mẩu chữ ngắn. Bạn thường trả tiền theo số token gửi vào và số token mô hình viết ra. Trợ lý viết mã còn một đặc điểm: mỗi lượt, nó gửi lại gần như toàn bộ lịch sử cuộc trò chuyện. Một tệp log dài đọc ở lượt thứ ba sẽ được gửi lại ở lượt thứ tư, thứ năm và mãi về sau, cho tới khi phiên được tóm gọn hoặc kết thúc.

Vì thế một lần đọc thừa không chỉ tốn một lần. Nhà cung cấp thường có bộ nhớ đệm giảm giá cho phần đầu không đổi, nên công cụ nén phải tránh sửa phần đó mỗi lượt, nếu không sẽ mất giảm giá và có khi tốn hơn. Đó là lý do README nói tới việc giữ lời nhắc hệ thống và phần đầu ổn định.

## Bốn cách gắn vào công việc

README nêu các hình thức sử dụng [S1]. Chọn hình thức nào quyết định mức độ bạn phải tin công cụ.

- **Thư viện:** bạn tự gọi `compress(messages)` trong mã. Bạn thấy rõ đầu vào và đầu ra, không có proxy giữ khoá. Đây là cách ít xâm lấn nhất.
- **Máy chủ MCP:** trợ lý được thêm công cụ nén và lấy lại, dùng khi nó thấy cần.
- **Proxy:** đặt một cổng trên máy, ứng dụng nói chuyện với cổng đó. Không phải sửa mã, nhưng mọi yêu cầu đi qua.
- **Bọc trợ lý:** `headroom wrap claude` chạy proxy và trỏ trợ lý vào đó cho phiên ấy; gỡ bằng `headroom unwrap`.

Người viết **suy luận** rằng nên bắt đầu từ thư viện nếu bạn viết ứng dụng, vì bạn kiểm được từng kết quả; còn người dùng trợ lý thì thử bọc trên một dự án không quan trọng trước.

## Cách nó làm việc

README mô tả chuỗi ba chặng [S1].

1. **CacheAligner** chỉ ra phần nội dung hay thay đổi có thể làm hỏng bộ nhớ đệm của nhà cung cấp; nó không tự sửa câu lệnh.
2. **ContentRouter** nhận dạng loại nội dung và chọn bộ nén: JSON, mã nguồn hay văn xuôi.
3. **CCR** giữ bản gốc trên máy; mô hình gọi `headroom_retrieve` khi cần đủ.

Tính đảo ngược này quan trọng: nén không có nghĩa là mất hẳn. Nhưng bản gốc có hạn: tài liệu CCR nêu thời gian sống mặc định một ngày và giới hạn dung lượng chung [S8]. Quá hạn thì không lấy lại được.

Có bốn cách dùng [S1]: thư viện gọi `compress(messages)`, proxy trên máy, lệnh bọc trợ lý, và máy chủ MCP.

## Tiết kiệm được bao nhiêu

README đưa bảng đo trên bốn kịch bản dựng sẵn, có hạt giống cố định để chạy lại [S1].

| Kịch bản | Giảm token đầu vào |
|---|---|
| Kết quả tìm mã | 21% |
| Gỡ sự cố vận hành | 57% |
| Khám phá mã nguồn | 42% |
| Phân loại vấn đề trên GitHub | 30% |

Với mảng JSON và dòng log lặp lại, mức giảm có thể trên 90%; văn xuôi và đầu ra đã đặc thì giảm rất ít [S1].

Đây là **số của chính dự án**, trên dữ liệu dựng theo dạng thật chứ không phải phiên làm việc của bạn. Tài liệu giới hạn cũng nói bảng tỷ lệ nén theo loại dữ liệu là phép đo một mẫu, không phải bộ đánh giá đã công bố, và khuyên tự đo [S3].

## Chỗ nó không giúp

Tài liệu giới hạn liệt kê rõ [S3].

- **Mã nguồn** phần lớn được giữ nguyên để không làm sai; bộ nén theo cây cú pháp bị khoá sau nhiều điều kiện an toàn.
- **Câu trả lời ngắn** dưới ngưỡng tối thiểu không nén, vì phí xử lý lớn hơn lợi ích.
- **Lời nhắc hệ thống** được giữ để không hỏng bộ nhớ đệm.
- **Phiên chỉ đọc và viết mã** hay **một lượt duy nhất** được lợi rất ít.

Ví dụ (**suy luận**): một buổi sửa giao diện gồm đọc và sửa tệp sẽ gần như không thấy khác biệt. Một buổi lần theo sự cố với hàng nghìn dòng log giống nhau mới là nơi công cụ phát huy.

## Đúng như cũ hay không

README công bố một bộ đánh giá, mỗi bài một trăm câu [S1]. Điểm toán không đổi, điểm trả lời đúng sự thật chênh 0,03, và hai bài hỏi đáp, gọi công cụ đạt 97% khi nén. Chính README ghi rằng với một trăm câu thì chênh lệch cỡ đó nằm trong khoảng tin cậy.

Người viết đọc kết quả này là: **chưa thấy** giảm chất lượng trên mẫu nhỏ, không phải **chứng minh** không giảm. Công việc của bạn, ví dụ đọc log tìm một dòng lạ giữa hàng nghìn dòng giống nhau, là trường hợp đáng tự kiểm: chính dòng khác biệt đó là thứ phải giữ.

## Thống kê và dữ liệu

Nén chạy trên máy; tài liệu nói không gửi câu lệnh hay nội dung tệp đi đâu để nén [S1]. Tuy nhiên:

- **Đèn hiệu ẩn danh bật sẵn.** Nó gửi tỷ lệ nén, bộ đếm, mã mô hình, hệ điều hành; không gửi câu lệnh, mã hay đường dẫn [S1]. Tắt bằng `HEADROOM_BEACON=off`, `HEADROOM_TELEMETRY=off`, `DO_NOT_TRACK=1` hoặc chạy không mạng [S1].
- **Hai công tắc khác nhau.** `HEADROOM_TELEMETRY` là thống kê tại máy, tắt sẵn; `HEADROOM_BEACON` là thứ gửi đi, bật sẵn. Tài liệu ghi giá trị lạ sẽ được hiểu là **bật** [S3].

Đặt nhầm chữ khi muốn tắt thì dữ liệu vẫn gửi, nên hãy dùng đúng giá trị `off`.

## Khoá đăng nhập và thư mục làm việc

Chính sách bảo mật nói proxy tất yếu xử lý cả lưu lượng và khoá đăng nhập của bạn [S4].

- Thư mục `~/.headroom` chứa cả thông tin đăng nhập lẫn nội dung yêu cầu được lưu đệm; coi là nhạy cảm, nhất là máy dùng chung [S4].
- Một số khoá được lưu theo thiết kế, ví dụ mã làm mới của GitHub Copilot khi bạn đăng nhập [S4].
- Log yêu cầu tuỳ chọn, nhất là `--log-messages`, ghi cả nội dung ra đĩa [S4].
- Đừng mở proxy ra internet mà không xác thực [S4].

Nếu bật bộ nhớ, dữ liệu trích ra mặc định nằm trong thư mục `.headroom/` cạnh mã của dự án [S4]. Hãy thêm nó vào `.gitignore` nếu chưa có (**suy luận**).

## Tự ghi vào tệp chỉ dẫn

Lệnh `headroom learn` đọc các phiên thất bại và viết lời sửa vào `CLAUDE.local.md` (mặc định, không đưa vào git), `CLAUDE.md`, `AGENTS.md` hay tệp tương tự [S1].

Tệp chỉ dẫn điều khiển hành vi trợ lý trong mọi phiên sau. Người viết **suy luận** rằng nên xem thay đổi đó như một bản vá mã: đọc khác biệt rồi mới giữ, nhất là khi phiên thất bại có chứa nội dung lấy từ bên ngoài.

## Cắt bớt đầu ra

Ngoài đầu vào, công cụ có thể thêm một dòng nhắc trợ lý trả lời gọn, đặt biến `HEADROOM_OUTPUT_SHAPER=1`; mặc định tắt [S1]. Đây là can thiệp vào cách mô hình trả lời, nên khi thấy trợ lý bỏ sót giải thích, hãy kiểm xem tính năng này có bật không.

## Một buổi đo thử

Đoạn này là **suy luận** của người viết, một cách đo đơn giản.

1. Chọn một việc bạn làm lặp lại, ví dụ đọc log của một lỗi đã biết đáp án.
2. Làm một lần không qua công cụ, ghi số token và kết quả.
3. Làm lại với `headroom wrap`, cùng câu hỏi.
4. So hai kết quả: có tìm ra đúng dòng lỗi không, token giảm bao nhiêu, có lần nào mô hình phải xin lại bản gốc.
5. Lặp vài lần; một lần may rủi không nói lên gì.

Nếu đáp án sai đi dù một lần, đừng bật cho loại việc đó. Nếu token giảm mà đáp án giữ nguyên qua nhiều lần, hãy mở rộng dần.

## Câu hỏi nên hỏi trước khi bật trong công ty

Đoạn này là **suy luận** của người viết.

- Chính sách có cho phép khoá mô hình đi qua một tiến trình trung gian trên máy không?
- Nội dung yêu cầu được lưu đệm ở đâu, bao lâu, ai đọc được?
- Đèn hiệu thống kê đã tắt trên mọi máy chưa?
- Khi công cụ hỏng, người dùng tắt nó ra sao và có biết là nó đang chạy không?
- Ai kiểm lại chất lượng câu trả lời sau mỗi lần nâng cấp?

Năm câu này ngắn, nhưng trả lời được chúng thì việc dùng công cụ mới thật sự có chủ. Nếu chưa ai nhận câu cuối, một bản nâng cấp làm sai một loại dữ liệu có thể đi vào sản xuất mà không ai hay.

## Đọc số liệu của một công cụ nén

Đoạn này là **suy luận** của người viết, áp dụng cho Headroom và các công cụ tương tự.

Một con số “giảm 90%” chưa nói gì cho đến khi bạn biết ba điều. Thứ nhất, **giảm của cái gì**: token đầu vào, đầu ra, hay tổng hoá đơn. Token đầu vào giảm mạnh có thể chỉ làm hoá đơn giảm ít, nếu phần lớn tiền nằm ở đầu ra hoặc đã được giảm giá nhờ bộ nhớ đệm. Thứ hai, **trên dữ liệu nào**: một mảng JSON lặp và một đoạn mã khác nhau rất xa, chính tài liệu giới hạn của dự án cho thấy vậy [S3]. Thứ ba, **so với gì**: so với việc gửi nguyên mọi thứ, hay so với một trợ lý vốn đã tự tóm gọn lịch sử.

Cũng nên hỏi công cụ tốn gì. README nêu độ trễ rất nhỏ, dưới một phần nghìn giây ở mức trung vị cho một kết quả khoảng mười nghìn token [S1]; đây cũng là số của dự án. Nhưng cái giá không chỉ là thời gian. Thêm một thành phần nghĩa là thêm chỗ để hỏng, thêm thứ phải cập nhật, và thêm một nơi giữ dữ liệu của bạn.

Vì thế người viết đề xuất ghi lại ba con số trong một tuần dùng thử: tổng tiền trả cho nhà cung cấp, số lần câu trả lời sai phải làm lại, và số lần phải tắt công cụ để gỡ rối. Nếu tiền giảm ít mà hai con số sau tăng, công cụ đang không trả được giá của nó. Nếu tiền giảm rõ và hai con số sau đứng yên, bạn có lý do để mở rộng.

## Phản biện

- **Số tiết kiệm do chính dự án đo,** trên kịch bản dựng sẵn.
- **Thêm một mắt xích** giữa bạn và nhà cung cấp: lỗi ở đó có thể làm sai lệch yêu cầu hoặc làm dừng phiên.
- **Đối tượng thương mại:** dự án bán bản doanh nghiệp; README nói phần trong kho vẫn mở theo Apache 2.0 [S1].
- **Phát hành thường xuyên,** chỉ bản mới nhất được sửa lỗi bảo mật [S4].
- **Bản gốc có hạn,** nên phiên dài có thể không lấy lại được [S8].

## Khi nào đáng dùng

Phần này là **suy luận**. Đáng thử khi công việc đầy log, JSON hay kết quả công cụ lặp lại và hoá đơn đầu vào lớn. Ít đáng khi bạn chủ yếu viết mã, phiên ngắn, hoặc không được phép đặt thêm lớp trung gian vào đường đi của khoá. Trong công ty, hãy hỏi người phụ trách bảo mật trước khi chạy proxy.

## Điều cần nhớ

- Nó làm gọn thứ trợ lý đọc, giữ bản gốc trong một thời gian.
- Mã nguồn phần lớn không được nén.
- Đèn hiệu thống kê bật sẵn, tắt bằng `HEADROOM_BEACON=off`.
- Proxy nhìn thấy khoá và lưu lượng của bạn.
- Tự đo trước khi tin con số tiết kiệm.

## Lưu ý

Bài đọc tệp ở commit `28b03933cebd` (22/12/2026), không cài, không chạy, không đo. Không phải khuyến nghị cài đặt. Giấy phép Apache 2.0 [S2]; số sao và fork lấy ngày 24/12/2026.

## Nguồn tham khảo

- [S1] [headroomlabs-ai/headroom — README.md, 2026](https://github.com/headroomlabs-ai/headroom/blob/28b03933cebde35596cd806410e61ea5d577f54a/README.md)
- [S2] [headroomlabs-ai/headroom — LICENSE, 2026](https://github.com/headroomlabs-ai/headroom/blob/28b03933cebde35596cd806410e61ea5d577f54a/LICENSE)
- [S3] [headroomlabs-ai/headroom — docs/content/docs/limitations.mdx, 2026](https://github.com/headroomlabs-ai/headroom/blob/28b03933cebde35596cd806410e61ea5d577f54a/docs/content/docs/limitations.mdx)
- [S4] [headroomlabs-ai/headroom — SECURITY.md, 2026](https://github.com/headroomlabs-ai/headroom/blob/28b03933cebde35596cd806410e61ea5d577f54a/SECURITY.md)
- [S5] [headroomlabs-ai/headroom — NOTICE, 2026](https://github.com/headroomlabs-ai/headroom/blob/28b03933cebde35596cd806410e61ea5d577f54a/NOTICE)
- [S6] [headroomlabs-ai/headroom — pyproject.toml, 2026](https://github.com/headroomlabs-ai/headroom/blob/28b03933cebde35596cd806410e61ea5d577f54a/pyproject.toml)
- [S7] [headroomlabs-ai/headroom — GitHub API (82.538 sao, 6.556 fork ngày 24/12/2026), 2026](https://github.com/headroomlabs-ai/headroom)
- [S8] [headroomlabs-ai/headroom — docs/content/docs/ccr.mdx, 2026](https://github.com/headroomlabs-ai/headroom/blob/28b03933cebde35596cd806410e61ea5d577f54a/docs/content/docs/ccr.mdx)
