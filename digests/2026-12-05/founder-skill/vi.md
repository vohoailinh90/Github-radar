# founder-skill: Các kỹ năng Claude thử nghiệm ý tưởng kinh doanh

![founder-skill: Các kỹ năng Claude thử nghiệm ý tưởng kinh doanh](card-vi.svg)

> Kiểm tra ý tưởng kinh doanh với ban cố vấn và 100 khách hàng mô phỏng trước khi ra mắt.

**Bộ kỹ năng Claude mã nguồn mở giúp đánh giá ý tưởng kinh doanh, khảo sát 100 người mua mô phỏng, tính tài chính CFO và lập kế hoạch trước khi ra mắt.**

## 🎯 Bạn sẽ làm ra được gì

Cài đặt thành công các kỹ năng vào thư mục Claude và hoàn tất kiểm thử tự động toàn bộ công cụ.

## Vấn đề nó giải quyết

Nhiều người khởi nghiệp tốn hàng nghìn USD ra mắt sản phẩm nhưng thất bại do định giá sai hoặc không lường trước điểm hòa vốn. Họ thiếu nguồn lực thuê cố vấn chiến lược, giám đốc tài chính hoặc tổ chức khảo sát thị trường quy mô lớn.

> 💡 **Hình dung đời thường:** Giống như tổ chức một buổi tổng duyệt thử nghiệm trước khi mở quán: có ban cố vấn phản biện gắt gao, kế toán trưởng rà soát chi phí từng món và 100 khách mời giả lập đến chê để sửa trước khi đón khách thật.

## Ai nên xem

- Người chuẩn bị khởi nghiệp muốn kiểm tra ý tưởng trước khi đầu tư vốn thật.
- Chủ dự án kinh doanh cần tính toán biên lợi nhuận, chi phí và điểm hòa vốn chi tiết.
- Lập trình viên muốn áp dụng kỹ năng Claude và sub-agents vào phân tích thực tế.

## ⚠️ Lưu ý trước khi dùng

- Khách hàng mô phỏng từ AI có xu hướng dễ tính, tỷ lệ mua chỉ là cận trên và cần kiểm chứng thực tế.
- Dự án không cung cấp lời khuyên tài chính, pháp lý hay thuế.
- Kết quả tính toán phụ thuộc hoàn toàn vào độ chính xác của số liệu đầu vào do bạn cung cấp.

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Python**: Phiên bản Python 3.8 hoặc mới hơn, chỉ dùng thư viện chuẩn, không cần pip install.  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Tải mã nguồn từ kho lưu trữ

**Mục đích:** Lấy toàn bộ mã nguồn của dự án về máy tính cá nhân.

1. Mở cửa sổ terminal trên máy tính.
2. Chạy lệnh clone để tải kho lưu trữ về máy.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
git clone https://github.com/Jakeschincariol/founder-skill.git
```

<sub>Căn cứ: `README`</sub>

### Bước 2 · Sao chép các kỹ năng vào thư mục Claude

**Mục đích:** Cài đặt các kỹ năng để sử dụng trực tiếp trong môi trường Claude.

1. Chạy lệnh sao chép toàn bộ thư mục kỹ năng vào thư mục skills cá nhân.

```bash
cp -r founder-skill/skills/founder-* ~/.claude/skills/
```

<sub>Căn cứ: `README`</sub>

### Bước 3 · Chạy kiểm thử hệ thống

**Mục đích:** Xác minh toàn bộ công cụ hoạt động chính xác bằng bộ kiểm thử tự động.

1. Chạy lệnh unittest trong terminal để quét và thực thi các bài kiểm tra trong thư mục tests.

```bash
python3 -m unittest discover -s tests -v
```

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Kiểm tra kết quả chạy lệnh unittest hoàn tất thành công trên toàn bộ các bài kiểm thử trong thư mục tests.

## 🩹 Lỗi thường gặp

| Hiện tượng | Cách xử lý | Căn cứ |
|---|---|---|
| Không dùng Claude Code và chỉ có giao diện chat Claude thông thường | Dán trực tiếp nội dung tệp SKILL vào đầu cuộc trò chuyện để chạy như một chế độ, chấp nhận không có sub-agents và công cụ Python. | `README` |

## 🚀 Làm tiếp

- Chạy chuỗi phân tích đầy đủ theo thứ tự từ board đến competitors, consumer, pricing, cfo và plan.
- Chạy lệnh founder-consumer với tùy chọn quick để đánh giá nhanh một ý tưởng mới.

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Hội đồng phản biện**: Ba thành viên hội đồng ảo áp dụng các khung lý thuyết chấm điểm ý tưởng và bỏ phiếu thông qua kèm danh sách điều kiện rủi ro cần xử lý. _(Căn cứ: `README`)_
2. **Quét đối thủ và người mua**: Thu thập dữ liệu đối thủ từ nguồn công khai, sau đó tạo 100 tác tử người mua đại diện cho khách mục tiêu để tìm lý do từ chối mua. _(Căn cứ: `README`)_
3. **Định giá và tài chính**: Xác định khoảng giá chấp nhận được bằng phương pháp Van Westendorp, thiết kế gói ưu đãi và tính toán biên lợi nhuận, điểm hòa vốn. _(Căn cứ: `README`)_
4. **Tổng hợp bản kế hoạch**: Tập hợp toàn bộ kết quả phân tích thành bản kế hoạch kinh doanh với kết luận tính toán tự động: Profitable, Not yet hoặc Incomplete. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **founder-board** | Hội đồng ba thành viên chấm điểm ý tưởng và đưa ra danh sách rủi ro cần xử lý | `README` |
| **founder-consumer** | Mô phỏng 100 tác tử người mua đại diện khách hàng để thu thập phản đối và tỷ lệ mua | `README` |
| **founder-cfo** | Tính toán kinh tế học đơn vị, biên lợi nhuận thực tế và điểm hòa vốn | `README` |
| **founder-plan** | Tổng hợp mọi dữ liệu thành bản kế hoạch kinh doanh và đưa ra phán quyết tự động | `README` |

## Học được gì từ thiết kế này

- Cách phân rã quy trình thẩm định kinh doanh thành từng kỹ năng chuyên biệt.
- Mô hình hóa khách hàng bằng swarm sub-agent để tìm ra các lý do từ chối mua hàng.
- Tách biệt phần tính toán số liệu bằng Python chuẩn khỏi phần lý luận của mô hình ngôn ngữ.

## Từ khóa

- **Buyer agent**: Tác tử AI đại diện cho một khách hàng tiềm năng với thông tin thu nhập, thói quen và phản đối riêng.
- **Unit economics**: Kinh tế học đơn vị: tính toán doanh thu, chi phí biến đổi và biên đóng góp trên một đơn vị sản phẩm bán ra.
- **Van Westendorp**: Phương pháp nghiên cứu độ nhạy cảm về giá thông qua 4 câu hỏi định giá để tìm khoảng giá chấp nhận được.

---

Nguồn dữ kiện: [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) · Giấy phép: MIT · 5.973 sao · Quét ngày 2026-12-05

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
