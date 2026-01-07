# Python Raw Socket Web Server

Dự án xây dựng một Web Server HTTP hoàn chỉnh từ con số 0 (Build from scratch) sử dụng thư viện `socket` của Python. Dự án minh họa cách hoạt động cốt lõi của Internet: Giao thức HTTP, xử lý Static Files (HTML/CSS), và phân tích dữ liệu POST.

## 🚀 Tính năng nổi bật

1.  **Zero Framework:** 100% Code thuần Python (Standard Library), không sử dụng Flask/Django.
2.  **Static File Serving:**
    * Xử lý file `.html` với header `Content-Type: text/html`.
    * Xử lý file `.css` tách riêng với header `Content-Type: text/css`.
3.  **POST Data Parsing:**
    * Nhận dữ liệu từ Form (x-www-form-urlencoded).
    * Giải mã ký tự đặc biệt (URL Decoding).
    * Tách dữ liệu Key-Value và hiển thị dưới dạng báo cáo.
4.  **Professional UI:** Giao diện Dashboard hiện đại, sử dụng CSS3 Flexbox.

## 📂 Cấu trúc dự án

```text
.
├── server.py       # Core Engine: Xử lý Socket, định tuyến và MIME types
├── index.html      # Giao diện người dùng (Dashboard HTML)
├── style.css       # File định dạng giao diện (được load bởi index.html)
└── README.md       # Tài liệu hướng dẫn