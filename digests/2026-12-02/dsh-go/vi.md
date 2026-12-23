# Dsh-Go: Chạy DeepSeek Harness trên điện thoại

![Dsh-Go: Chạy DeepSeek Harness trên điện thoại](card-vi.svg)

> Đem DeepSeek Harness bỏ túi: chạy trực tiếp trên điện thoại hoặc điều khiển máy tính từ xa.

**Ứng dụng Android chạy DeepSeek Harness bản di động, tích hợp môi trường Linux cục bộ và khả năng điều khiển máy tính từ xa.**

## 🎯 Bạn sẽ làm ra được gì

Cài đặt thành công ứng dụng DSH Go trên Android hoặc tự biên dịch từ mã nguồn, sẵn sàng trò chuyện và chạy môi trường Linux.

## Vấn đề nó giải quyết

Người dùng muốn sử dụng DeepSeek Harness ngay trên thiết bị di động mà không phải phụ thuộc hoàn toàn vào máy tính bàn. Việc thiếu một ứng dụng di động chính thức khiến việc theo dõi tác vụ và tương tác khi di chuyển trở nên khó khăn.

> 💡 **Hình dung đời thường:** Giống như việc bạn thu nhỏ cả một chiếc máy tính mạnh mẽ để bỏ vào túi áo, mang theo trợ lý AI đi bất cứ đâu.

## Ai nên xem

- Người dùng Android muốn sử dụng DeepSeek Harness trực tiếp trên điện thoại
- Lập trình viên muốn tự biên dịch ứng dụng từ mã nguồn Dart/Flutter
- Người dùng cần điều khiển máy tính hoặc máy chủ từ xa thông qua thiết bị di động

## ⚠️ Lưu ý trước khi dùng

- Ứng dụng yêu cầu thiết bị Android 8.0 trở lên và khoảng 1 GB không gian trống cho môi trường cục bộ
- DSH Go là dự án mã nguồn mở cộng đồng, không phải sản phẩm chính thức từ DeepSeek
- Việc sử dụng các công cụ tự động hoặc điều khiển hệ thống có thể tiềm ẩn rủi ro về dữ liệu và bảo mật nếu không cẩn thận

## 🧰 Chuẩn bị trước khi bắt đầu

_Đánh dấu từng mục khi đã có đủ._

- [ ] **Android 8.0 (API 26) trở lên**: Yêu cầu hệ điều hành cho thiết bị Android  
  <sub>Căn cứ: `README`</sub>
- [ ] **Không gian lưu trữ trống khoảng 1 GB**: Dành cho việc chuẩn bị môi trường chạy cục bộ trên điện thoại  
  <sub>Căn cứ: `README`</sub>
- [ ] **Hệ điều hành Linux x86_64**: Dành cho nhà phát triển muốn xây dựng từ mã nguồn  
  <sub>Căn cứ: `README`</sub>

## 🗺️ Lộ trình

![Lộ trình](path-vi.svg)

## 🪜 Làm theo từng bước

### Bước 1 · Tải mã nguồn

**Mục đích:** Lấy toàn bộ mã nguồn của dự án từ GitHub về máy tính để bắt đầu quá trình biên dịch.

1. Mở terminal trên máy tính Linux x86_64
2. Chạy lệnh nhân bản kho lưu trữ
3. Di chuyển vào thư mục dự án vừa tải

_Gõ hoặc dán từng dòng, theo thứ tự._

```bash
git clone https://github.com/ccch1mneyyy/dsh-go.git
cd dsh-go
```

✅ **Bạn sẽ thấy:** Thư mục dự án dsh-go xuất hiện trên máy tính với đầy đủ mã nguồn.

<sub>Căn cứ: `README`</sub>

### Bước 2 · Thiết lập công cụ

**Mục đích:** Cài đặt các gói công cụ, JDK, Flutter và Android SDK/NDK cần thiết cho việc biên dịch.

1. Chạy script thiết lập công cụ
2. Nạp biến môi trường vào phiên làm việc

```bash
bash tooling/setup-toolchain.sh
source tooling/env.sh
```

✅ **Bạn sẽ thấy:** Công cụ được cài đặt và cấu hình thành công trong thư mục làm việc.

<sub>Căn cứ: `README`</sub>

### Bước 3 · Xây dựng runtime cho kiến trúc ARM64

**Mục đích:** Tạo môi trường Linux runtime cho các dòng điện thoại phổ biến.

1. Chạy script build runtime cho kiến trúc arm64-v8a

```bash
bash runtime/build-runtime.sh arm64-v8a
```

✅ **Bạn sẽ thấy:** Runtime hoàn tất quá trình biên dịch cho kiến trúc arm64.

<sub>Căn cứ: `README`</sub>

### Bước 4 · Biên dịch tệp APK

**Mục đích:** Đóng gói ứng dụng thành tệp cài đặt APK dành cho Android.

1. Chạy script xây dựng APK cho kiến trúc arm64

```bash
DSH_BETA_TOKEN_FILE= bash tooling/build-apk.sh -f arm64 --keep-daemon
```

✅ **Bạn sẽ thấy:** Tệp APK được tạo ra tại app/build/app/outputs/flutter-apk/app-arm64-release.apk.

<sub>Căn cứ: `README`</sub>

## ✔️ Kiểm tra kết quả

Kiểm tra tệp APK đầu ra tại đường dẫn app/build/app/outputs/flutter-apk/app-arm64-release.apk hoặc cài đặt tệp APK tải từ trang phát hành lên điện thoại Android.

## 🚀 Làm tiếp

- Cấu hình nhà cung cấp mô hình và kết nối máy tính
- Khám phá tính năng điều khiển điện thoại và quản lý plugin

## 🔍 Bên trong nó hoạt động ra sao

![Bên trong nó hoạt động ra sao](flow-vi.svg)

![Bên trong nó hoạt động ra sao](steps-vi.svg)

1. **Khởi động**: Khởi động ứng dụng trên Android và chọn chạy môi trường Linux cục bộ hoặc kết nối máy tính từ xa. _(Căn cứ: `README`)_
2. **Xử lý yêu cầu**: Giao diện nhận lệnh từ người dùng và chuyển tiếp tới engine DeepSeek Harness chạy trong ứng dụng hoặc máy chủ. _(Căn cứ: `README`)_
3. **Thực thi**: Engine thực thi các tác vụ, hiển thị kết quả qua giao diện chat bản địa hoặc qua trang web tích hợp. _(Căn cứ: `README`)_

### Các mảnh ghép

| | Các mảnh ghép | Căn cứ |
|---|---|---|
| **DSH Engine** | Chạy môi trường Linux và xử lý tác vụ cốt lõi trên điện thoại. | `README` |
| **Flutter Interface** | Cung cấp giao diện người dùng trên Android và các nền tảng khác. | `README` |
| **DSH Remote** | Hỗ trợ kết nối và điều khiển máy tính hoặc máy chủ từ xa. | `README` |

## Học được gì từ thiết kế này

- Cách xây dựng ứng dụng di động tích hợp môi trường Linux không cần Root
- Kỹ thuật biên dịch ứng dụng Flutter kết hợp runtime tùy chỉnh cho Android
- Phương pháp kết nối điều khiển máy tính từ xa từ thiết bị di động

## Từ khóa

- **DeepSeek Harness**: Hệ thống mã nguồn mở làm nền tảng cho các công cụ tương tác AI và lập trình.
- **APK**: Định dạng tệp cài đặt được sử dụng bởi hệ điều hành Android.
- **PRoot**: Công cụ giả lập môi trường Linux cho phép chạy ứng dụng mà không cần quyền Root.

---

Nguồn dữ kiện: [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) · Giấy phép: AGPL-3.0 · 36.928 sao · Quét ngày 2026-12-02

_Nội dung do AI tóm tắt từ README và cấu trúc repo; hãy đọc repo gốc trước khi dùng._
