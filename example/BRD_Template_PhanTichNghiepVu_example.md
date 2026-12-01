# TÀI LIỆU PHÂN TÍCH NGHIỆP VỤ
# Business Requirements Document (BRD)

---

## THÔNG TIN TÀI LIỆU

| Thông tin | Nội dung |
|---|---|
| Tên dự án | `[TÊN DỰ ÁN]` |
| Khách hàng | `[TÊN CÔNG TY KHÁCH HÀNG]` |
| Lĩnh vực | `[VÍ DỤ: Sản xuất dệt may / Logistics / Giáo dục...]` |
| Phiên bản | `v1.0` |
| Ngày lập | `[DD/MM/YYYY]` |
| Người lập | `[TÊN BA / CÔNG TY PHÁT TRIỂN]` |
| Trạng thái | `Draft` / `For Review` / `Approved` |
| Mật độ bảo mật | `Confidential` |

---

## PHẦN 1 — BỐI CẢNH & VẤN ĐỀ

### 1.1. Giới thiệu doanh nghiệp khách hàng

> *Mô tả ngắn 3–5 câu về khách hàng: tên, ngành nghề, quy mô, thị trường, vị trí địa lý. Mục tiêu: thể hiện bạn đã hiểu khách trước khi đề xuất giải pháp.*

Công ty `[TÊN CÔNG TY]` là doanh nghiệp `[ngành nghề]` với quy mô `[X]` nhân sự, hoạt động tại `[địa điểm]`. Hiện tại công ty đang phục vụ `[thị trường nội địa / xuất khẩu]` với sản lượng `[...]` đơn hàng mỗi `[tháng/năm]`.

---

### 1.2. Thực trạng và điểm đau

> *Liệt kê các vấn đề khách đang gặp phải — phân theo lĩnh vực. Giữ nguyên ngôn ngữ của khách hàng.*

> *Bảng hiện trạng đặt trước bảng điểm đau: ai đang làm, bằng công cụ gì, hệ quả là gì.*

| Bước | Ai | Đang làm bằng gì | Hệ quả |
|------|----|------------------|--------|
| 1 | Kinh doanh | Excel | Kho không thấy đơn ngay |
| 2 | Kho | Sổ giấy | Kế toán chờ chứng từ |
| 3 | Kế toán | Chờ giấy | Lãnh đạo chờ báo cáo |

| # | Lĩnh vực | Vấn đề hiện tại |
|---|---|---|
| 1 | `[Nhân sự]` | `[Mô tả vấn đề cụ thể]` |
| 2 | `[Sản xuất]` | `[Mô tả vấn đề cụ thể]` |
| 3 | `[Kế toán]` | `[Mô tả vấn đề cụ thể]` |
| 4 | `[Báo cáo]` | `[Mô tả vấn đề cụ thể]` |
| 5 | `[...]` | `[...]` |

---

### 1.3. Mục tiêu dự án

> *3–5 mục tiêu cụ thể, gắn với kết quả kinh doanh — không phải mục tiêu kỹ thuật.*

- ✅ `[Mục tiêu 1 — ví dụ: Số hóa toàn bộ quy trình vận hành, giảm phụ thuộc vào Excel và giấy tờ]`
- ✅ `[Mục tiêu 2 — ví dụ: Lãnh đạo có báo cáo realtime để ra quyết định chính xác hơn]`
- ✅ `[Mục tiêu 3 — ví dụ: Giảm sai sót trong tính lương, chấm công]`
- ✅ `[Mục tiêu 4]`
- ✅ `[Mục tiêu 5]`

---

## PHẦN 2 — TỔNG QUAN GIẢI PHÁP

### 2.1. Các mảng việc

> *Một mind map: tâm là việc công ty cần điều hành, mỗi nhánh là một nhóm trong bảng 2.2, mỗi lá là một việc ngắn. Không vẽ tầng nền tảng, phân quyền, workflow hay tích hợp.*

```mermaid
mindmap
  root((Điều hành công ty))
    Bán hàng
      Nhận đơn
    Kho và sản xuất
      Xuất hàng
    Tiền và báo cáo
      Lãnh đạo xem số
    Quy tắc chung
      Ai được duyệt
      Ai được xem số nào
```

---

### 2.2. Danh sách phân hệ tổng thể

> *Bảng tóm tắt toàn bộ phân hệ — khách nhìn vào đây là thấy ngay toàn bộ hệ thống.*

| STT | Tên phân hệ | Mô tả một dòng | Nhóm | Phase |
|---|---|---|---|---|
| 1 | `[Tên phân hệ]` | `[Mô tả ngắn gọn]` | `[Nhóm]` | `[1/2/3]` |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

---

### 2.3. Một việc đi từ đầu đến báo cáo

> *Cùng một việc đã kể ở mục 1.2. Mỗi dòng là một bộ phận bàn giao việc.*

| Thứ tự | Bộ phận | Việc bàn giao |
|--------|---------|---------------|
| 1 | Kinh doanh | Nhận đơn |
| 2 | Kho | Xuất hàng |
| 3 | Kế toán | Ghi nhận |
| 4 | Lãnh đạo | Xem báo cáo |

---

## PHẦN 3 — CHI TIẾT TỪNG PHÂN HỆ

> *Lặp lại block dưới đây cho từng phân hệ. Mỗi phân hệ là một mục 3.x. Giữ nguyên cấu trúc — chỉ thay nội dung. Không tách mục con 3.x.1 cho từng chức năng.*

---

### 3.1. `[TÊN PHÂN HỆ]`

> *Bảng hai cột. Mỗi ô một câu: ai làm gì. Nếu mảng có từ ba nhóm việc, thêm một mind map: một tâm, ba hoặc bốn nhánh, mỗi lá khoảng sáu chữ.*

| Hôm nay | Khi có hệ thống |
|---------|-----------------|
| Bộ phận ghi Excel, bộ phận kia đối chiếu tay | Bộ phận tạo việc, bộ phận kia thấy kết quả ngay |

**🔴 Vấn đề hiện tại**

> `[Mô tả 2–3 câu: doanh nghiệp đang gặp vấn đề gì ở lĩnh vực này? Dùng ngôn ngữ của khách, không dùng IT jargon.]`

**Cách xử lý**

> `[Mô tả 2–3 câu: phân hệ này giải quyết vấn đề trên như thế nào?]`

**Việc chính**

> *4–7 chức năng nghiệp vụ của phân hệ này. Mỗi mô tả một câu: ai làm việc gì, thay cho cách làm hiện tại. Không mô tả màn hình hay thành phần kỹ thuật.*

| Việc trên hệ thống | Ai làm, thay cho việc gì |
|---|---|
| `[Tạo đơn bán]` | `[Nhân viên lập đơn từ báo giá đã duyệt, không nhập lại trên Excel]` |
| `[Chức năng 2]` | `[Một câu]` |
| `[Chức năng 3]` | `[Một câu]` |
| `[Chức năng 4]` | `[Một câu]` |

**🎯 Lợi ích đạt được**

- `[Lợi ích 1 — càng định lượng càng tốt: "Giảm X% thời gian...", "Tiết kiệm Y giờ/tháng..."]`
- `[Lợi ích 2]`
- `[Lợi ích 3]`

---

### 3.2. `[TÊN PHÂN HỆ]`

**🔴 Vấn đề hiện tại**

> `[...]`

**Cách xử lý**

> `[...]`

**Việc chính**

| Việc trên hệ thống | Ai làm, thay cho việc gì |
|---|---|
| `[...]` | `[Một câu]` |

**🎯 Lợi ích đạt được**

- `[...]`

---

> *(Tiếp tục thêm block 3.X cho từng phân hệ)*

---

## PHẦN 4 — LỢI ÍCH TỔNG THỂ KHI TRIỂN KHAI

### 4.1. Bảng so sánh Trước / Sau

| Lĩnh vực | ❌ Trước khi có hệ thống | ✅ Sau khi có hệ thống |
|---|---|---|
| `[Lĩnh vực 1]` | `[Mô tả thực trạng]` | `[Mô tả cải thiện]` |
| `[Lĩnh vực 2]` | `[...]` | `[...]` |
| `[Lĩnh vực 3]` | `[...]` | `[...]` |
| `[Lĩnh vực 4]` | `[...]` | `[...]` |
| `[Lĩnh vực 5]` | `[...]` | `[...]` |

---

### 4.2. Nhóm lợi ích chiến lược

> *4 nhóm lợi ích lớn — viết ngắn gọn, súc tích, đánh vào tư duy đầu tư của lãnh đạo.*

🚀 **Tăng năng suất lao động**

> `[2–3 câu mô tả cụ thể: tự động hóa thay thế thủ công ở đâu, tiết kiệm bao nhiêu thời gian...]`

🎯 **Minh bạch & Kiểm soát toàn diện**

> `[Dữ liệu tập trung, có lịch sử thao tác, ai làm gì đều được ghi nhận...]`

📊 **Ra quyết định dựa trên dữ liệu**

> `[Lãnh đạo có dashboard realtime, báo cáo theo kỳ, không cần chờ nhân viên tổng hợp...]`

💰 **Tối ưu chi phí vận hành**

> `[Giảm sai sót, giảm hàng lỗi, giảm tồn kho dư thừa, giảm nhân lực xử lý thủ công...]`

---

## PHẦN 5 — PHỤ LỤC

### 5.1. Danh sách câu hỏi cần làm rõ

> *Những điểm chưa rõ cần confirm lại với khách hàng trước khi chốt scope.*

| # | Câu hỏi | Người trả lời | Deadline |
|---|---|---|---|
| 1 | `[Câu hỏi cần làm rõ]` | `[Phòng ban khách]` | `[Ngày]` |
| 2 | `[...]` | `[...]` | `[...]` |

---

### 5.2. Lịch sử thay đổi tài liệu (Change Log)

| Phiên bản | Ngày | Người thay đổi | Nội dung thay đổi |
|---|---|---|---|
| v1.0 | `[DD/MM/YYYY]` | `[Tên]` | Tạo mới tài liệu |
| v1.1 | | | |

---

### 5.3. Glossary — Giải thích thuật ngữ

> *Giải thích các thuật ngữ chuyên ngành hoặc IT có trong tài liệu để khách hàng dễ hiểu.*

| Thuật ngữ | Giải thích |
|---|---|
| `[BOM]` | `[Danh sách nguyên vật liệu cho một sản phẩm]` |
| `[NVL]` | `[Nguyên vật liệu]` |
| `[...]` | `[Chỉ từ chuyên môn thật sự xuất hiện trong bài. Không đưa In Scope, Out of Scope, Go-live, Phase, Dashboard, Realtime]` |

---

*Tài liệu này được lập bởi `[TÊN CÔNG TY PHÁT TRIỂN]` dựa trên thông tin thu thập từ khách hàng. Mọi nội dung mang tính bảo mật — vui lòng không chia sẻ ra ngoài.*
