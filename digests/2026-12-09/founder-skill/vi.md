# Kiểm thử ý tưởng kinh doanh với các kỹ năng Claude miễn phí

![Kiểm thử ý tưởng kinh doanh với các kỹ năng Claude miễn phí](card-vi.svg)

> Kiểm tra doanh nghiệp của bạn trước khi ra mắt với hội đồng AI và người mua ảo.

**Các kỹ năng Claude miễn phí giúp bạn kiểm thử ý tưởng kinh doanh, phân tích tài chính và mô phỏng khách hàng tiềm năng mà không cần tài khoản hay API key.**

## 🎯 Bạn sẽ làm ra được gì

Người dùng cài đặt và sở hữu các kỹ năng Claude để chạy mô phỏng hội đồng quản trị, phân tích đối thủ, khảo sát người tiêu dùng và tính toán tài chính.

## Vấn đề nó giải quyết

Nhiều người khởi nghiệp tốn kém thời gian và tiền bạc để rồi phát hiện ra sản phẩm không có người mua. Thiếu một quy trình kiểm định ý tưởng và mô phỏng phản ứng thị trường trước khi bắt tay làm khiến rủi ro thất bại tăng cao.

> 💡 **Hình dung đời thường:** Giống như việc đưa bản vẽ ngôi nhà cho kỹ sư và thợ xây kiểm tra kỹ lưỡng từng góc trước khi đổ móng.

## Ai nên xem

- Nhà sáng lập khởi nghiệp muốn kiểm tra ý tưởng trước khi đầu tư
- Người làm sản phẩm muốn phân tích đối thủ và mô phỏng khách hàng
- Lập trình viên và nhân viên văn phòng muốn khám phá các kỹ năng AI

## ⚠️ Lưu ý trước khi dùng

- Hội đồng quản trị áp dụng các khung lý thuyết tóm tắt, không phải là chuyên gia thực tế.
- Bảng khảo sát người tiêu dùng là mô phỏng, ngôn ngữ của mô hình có xu hướng dễ dãi nên cần xác thực thực tế.
- Các con số tài chính phụ thuộc hoàn toàn vào độ chính xác của đầu vào bạn cung cấp.

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Python 3.8 hoặc mới hơn**: Cần thiết để chạy các công cụ Python tích hợp sẵn.  
  <sub>Căn cứ: `README`</sub>
- [ ] **Claude hoặc Claude Code**: Môi trường để cài đặt và sử dụng các kỹ năng.  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Cài đặt kỹ năng vào Claude

**Mục đích:** Đưa các kỹ năng phân tích và kiểm thử vào môi trường làm việc của bạn.

1. Mở terminal và sao chép kho lưu trữ về máy.
2. Sao chép các thư mục kỹ năng vào thư mục cấu hình của Claude.

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
git clone https://github.com/Jakeschincariol/founder-skill.git
cp -r founder-skill/skills/founder-* ~/.claude/skills/
```

✅ **Bạn sẽ thấy:** Các thư mục kỹ năng được đặt đúng vị trí trong thư mục cấu hình.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Khởi tạo bảng khảo sát người tiêu dùng

**Mục đích:** Tạo các thẻ nhân vật khách hàng mục tiêu để mô phỏng phản ứng mua hàng.

1. Chạy lệnh khởi tạo bảng khảo sát từ tệp khách hàng và thông tin bài thuyết trình mẫu.

```bash
python3 skills/founder-consumer/panel.py init --customer founder/customer.json --pitch founder/pitch.md
```

✅ **Bạn sẽ thấy:** Các bản tóm tắt cho từng người mua được tạo ra để kiểm thử.

<sub>Căn cứ: `README`</sub>

### Bước 3 · Phân tích khoảng giá chấp nhận được

**Mục đích:** Xác định mức giá tối ưu dựa trên câu trả lời của bảng khảo sát.

1. Chạy công cụ Van Westendorp để tính toán khoảng giá từ dữ liệu trả lời của bảng khảo sát.

```bash
python3 skills/founder-pricing/van_westendorp.py founder/panel/answers --price 6.50
```

✅ **Bạn sẽ thấy:** Hiển thị điểm giá rẻ, đắt, tối ưu và điểm bàng quan.

<sub>Căn cứ: `README`</sub>

### Bước 4 · Tổng hợp kế hoạch kinh doanh

**Mục đích:** Biên soạn toàn bộ dữ liệu thành một kế hoạch kinh doanh hoàn chỉnh kèm theo phán quyết.

1. Chạy lệnh biên tập để tạo kế hoạch từ thư mục chứa dữ liệu dự án.

```bash
python3 skills/founder-plan/compile.py --dir founder
```

✅ **Bạn sẽ thấy:** Tệp kế hoạch kinh doanh hoàn chỉnh với phán quyết được tính toán tự động.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Chạy bộ kiểm thử đơn vị của dự án để xác nhận các công cụ hoạt động chính xác.

## 🚀 Làm tiếp

- Chạy lệnh kiểm thử đơn vị Python
- Thử nghiệm với ý tưởng kinh doanh thực tế của riêng bạn

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Hội đồng quản trị AI**: Đánh giá ý tưởng dựa trên các khung lý thuyết kinh doanh đã được xuất bản. _(Căn cứ: `README`)_
2. **Mô phỏng người tiêu dùng**: Tạo nhóm tác nhân người mua dựa trên khách hàng mục tiêu để kiểm tra các phản hồi và sự phản đối. _(Căn cứ: `README`)_
3. **Phân tích tài chính**: Tính toán đơn vị kinh tế, biên lợi nhuận, điểm hòa vốn và dòng tiền cần thiết. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **Founder Board** | Đóng vai hội đồng quản trị chấm điểm và tìm rủi ro chết người. | `README` |
| **Consumer Panel** | Mô phỏng người mua để kiểm tra tỷ lệ mua hàng. | `README` |
| **CFO Tool** | Tính toán kinh tế đơn vị và các kịch bản tài chính. | `README` |
| **Pricing Strategist** | Xác định dải giá tối ưu bằng phương pháp Van Westendorp. | `README` |

## Học được gì từ thiết kế này

- Cách cấu trúc các kỹ năng cho trợ lý AI để phân tích kinh doanh
- Phương pháp mô phỏng người tiêu dùng bằng các tác nhân AI độc lập
- Cách áp dụng các mô hình tài chính đơn vị vào kiểm định startup

## Từ khóa

- **Unit Economics**: Phân tích doanh thu và chi phí trực tiếp liên quan đến một đơn vị sản phẩm bán ra.
- **Van Westendorp**: Phương pháp nghiên cứu định giá dựa trên cảm nhận của khách hàng về mức giá rẻ hay đắt.

---

Nguồn dữ kiện: [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) · Giấy phép: MIT · 6.300 sao · Quét ngày 2026-12-09

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
