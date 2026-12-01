# BRD Template — Phân tích nghiệp vụ

**Một file duy nhất** cho pipeline `@business-discovery-orchestrator`: brief copy-paste, quy tắc viết, **CSS** (cùng họ `document-style.md`), và skeleton BRD có style cho khách hàng.

**Used by:** `writer-agent` (bước W), `ba-agent` (cấu trúc draft), `business-discovery-orchestrator`.

**Cấu trúc mục:** `BRD_Template_PhanTichNghiepVu.md` — thông tin tài liệu và Phần 1–5. Ngôn ngữ và mục cấm: §B.2, §B.3.

---

## A. Khởi động pipeline — copy prompt

```text
@business-discovery-orchestrator
Use business-discovery-orchestrator.

Execution mode: interactive
Template: templates/brd-template.md
Score threshold: 75
Output dir: artifacts/01-business-discovery

Project name: [Tên dự án]
Customer: [Tên công ty khách]
Industry: [Ngành]
Contact: [Người ra quyết định]

Current situation:
- [Công cụ hiện tại, quy mô, quy trình...]

Pain points:
1. [Vấn đề 1 — ngôn ngữ khách]
2. [Vấn đề 2]

Goals:
- [Mục tiêu kinh doanh]

Locale: vi
Constraints: [...]
Priority: [...]
```

`Locale`: `vi` (mặc định) hoặc `en`. Bản `.md` không có mục Ngoài phạm vi, Giai đoạn sau, Quy tắc nghiệp vụ (§B.3).

User gates: form chọn đáp án — [`user-question-pack.md`](../skills/business-discovery-orchestrator/references/pipeline/user-question-pack.md).

Manifest: skill tạo `job.yaml` trong `output_dir` — [`artifacts/README.md`](../artifacts/README.md).

---

## B. Khi nào dùng & quy tắc Writer

| | |
|---|---|
| **Audience** | Lãnh đạo, chủ đầu tư, trưởng nghiệp vụ — không jargon IT |
| **Input** | `business_overview_draft.md`, `domain_context.md`, brief, BLOCKING answers |
| **Output** | `artifacts/01-business-discovery/business_overview.md` |

### B.1. Hình cho người đọc nghiệp vụ (SSoT cho `business_overview.md`)

**Mục tiêu:** đọc lướt 5 phút vẫn nắm được việc đang kẹt, các mảng việc và lợi ích. Hình nói nghiệp vụ. Bản gửi khách thuần business.

Hai kiểu hình, không thêm kiểu thứ ba:

| Kiểu | Trả lời | Dùng ở |
|------|---------|--------|
| **Mind map** | Gồm những việc gì | Hình 2 tại 2.1. Thêm một map trong thẻ Phần 3 khi mảng đó có từ ba nhóm việc trở lên |
| **Bảng** | Việc đi qua ai | Hình 1 tại 1.2, Hình 3 tại 2.3, Hình 3.n trong mỗi phân hệ |

| Nguyên tắc | Quy tắc |
|------------|---------|
| **Tỷ lệ** | Phần lớn trang là mind map, bảng và `impact-table`. Đoạn văn ngắn |
| **Đoạn văn** | Tối đa **2 câu** mỗi mục con. **Ngoại lệ 1.1:** 3–5 câu giới thiệu doanh nghiệp |
| **Câu dẫn** | Một câu ngay dưới tiêu đề tài liệu: việc đang kẹt ở đâu và từng mảng việc gỡ ra sao. Không mở mục Tóm tắt điều hành |
| **Callout** | Mỗi `callout` trong Phần 3: **1 câu**, chỉ khi bảng Hôm nay / Khi có hệ thống chưa nói hết |
| **Mermaid** | Chỉ `mindmap`, bọc trong `diagram-panel`. Cấm `flowchart`, `subgraph`, `sequenceDiagram`, `classDef`, sơ đồ thực thể, mũi tên dữ liệu |
| **Mind map** | Một tâm, ba hoặc bốn nhánh. Mỗi lá khoảng sáu chữ, là việc hoặc quy tắc. Tâm là thỏa thuận nghiệp vụ hoặc tên mảng việc |
| **Nhãn** | Bộ phận, việc, công cụ đang dùng (Excel, giấy, điện thoại). Cấm nhãn cơ sở dữ liệu, API, service, màn hình, tài khoản đăng nhập, phạm vi dữ liệu, nhật ký thao tác |
| **Không vẽ tầng kỹ thuật** | Không đặt khối phân quyền, workflow hay tích hợp nằm dưới các mảng việc. Việc "ai thuộc đâu, ai được duyệt, ai được xem số nào" là một mảng trong bảng 2.2. Tâm map của mảng đó là **Quy tắc chung của công ty** |
| **Đánh số hình** | Hình 1 tại 1.2, Hình 2 tại 2.1, Hình 3 tại 2.3. Map trong Phần 3 đánh Hình 3.n. Bảng Hôm nay / Khi có hệ thống không đánh số hình |

**Lời trên lá map — viết thành việc:**

| Không ghi | Ghi |
|-----------|-----|
| Nền tảng (làm tâm hình) | Quy tắc chung của công ty |
| Tài khoản đăng nhập | Mỗi người một danh tính riêng |
| Phạm vi dữ liệu | Ai được xem số của nhà máy nào |
| Nhật ký thao tác | Biết ai đã duyệt, ai đã sửa |
| Vai trò | Việc từng chức danh được làm |

**Hình bắt buộc:**

| # | Vị trí | Hình | Nội dung |
|---|--------|------|----------|
| H1 | 1.2 Thực trạng | Hình 1 | Bảng: Bước, Ai, Đang làm bằng gì, Hệ quả. Đặt trước bảng điểm đau |
| H2 | 2.1 Các mảng việc | Hình 2 | Mind map. Nhánh khớp cột Nhóm hoặc từng dòng bảng 2.2 |
| H3 | 2.3 Một việc mẫu | Hình 3 | Bảng: Thứ tự, Bộ phận, Việc bàn giao. Cùng một việc đã kể ở Hình 1 |
| H4 | Mỗi phân hệ | Bảng | Hai cột Hôm nay và Khi có hệ thống. Mỗi ô một câu: ai làm gì |
| H5 | Phân hệ có từ ba nhóm | Hình 3.n | Mind map của riêng mảng đó. Không vẽ map cho từng chức năng |

**Việc chính trong mỗi phân hệ:** bảng **Việc trên hệ thống** | **Ai làm, thay cho việc gì**. Khoảng 4–7 dòng; dưới 4 dòng thì ghi một câu vì sao không đủ căn cứ, không bịa thêm. Mỗi ô phải là một câu: ai làm việc gì, thay cho cách làm hiện tại. Việc thuộc đúng phân hệ đó và gắn với một điểm đau ở 1.2 khi có căn cứ. Không tạo heading `3.x.y`. Không mô tả màn hình, API hay module kỹ thuật.

**Writer:**

1. Copy **toàn bộ CSS** mục **C** vào `<style>` đầu file output.
2. Điền skeleton **D** theo mẫu **D.1**. Mind map nằm trong `diagram-panel`. Bảng Hình 1, Hình 3 và Hôm nay / Khi có hệ thống là bảng thường.
3. Không đưa mục A/B/C/E vào bản giao khách.
4. Thiếu số liệu → token theo §B.2.
5. Mỗi dòng bảng phân hệ (2.2) = một `report-item` Phần 3 (`item-badge` P1, P2, …) kèm bảng Hôm nay | Khi có hệ thống và bảng Việc trên hệ thống. Mind map chỉ khi mảng đó có từ ba nhóm việc.
6. `business_overview_draft.md` traceability — **không** copy sang bản khách.
7. Không áp quy tắc Mermaid của `document-style.md` cho tài liệu này.

---

### B.2. Ngôn ngữ bản giao (`locale`)

| | |
|---|---|
| **Mặc định** | `vi` — tiếng Việt |
| **Tuỳ chọn** | `en` — English |
| **Nguồn** | `job.yaml` → `locale`. User không nói thì `vi` |
| **Áp dụng** | `domain_context.md`, `business_overview_draft.md`, `business_overview.md` |

**Khi `locale: vi` — văn phong tài liệu nghiệp vụ Việt Nam:**

- Tiêu đề, bảng, chú thích hình và câu viết bằng tiếng Việt đủ chủ ngữ–vị ngữ, lịch sự, súc tích. Không văn nói, không câu lai.
- Không trộn Anh–Việt trong cùng tiêu đề hoặc cùng câu. Không viết kiểu "Thực trạng & Pain Points", "In Scope", "Future phases", "Business rules".
- Chỉ giữ ngôn ngữ gốc với **thuật ngữ chuyên môn** hoặc tên riêng không có cách nói tự nhiên (ví dụ: ERP, BOM, SKU, KPI). Mỗi từ đó có một dòng ở mục 5.3.
- Trạng thái: `Nháp` / `Chờ xem xét` / `Đã phê duyệt`. Bảo mật: `Mật`. Thiếu số: `[cần xác nhận]`. Chú thích hình: `Hình 1`, `Hình 3.1`.

**Khi `locale: en`:** cùng cây mục, toàn bộ bằng tiếng Anh. Thiếu số: `[to be confirmed]`. Chú thích hình: `Figure 1`. Thuật ngữ ngành giải thích ở 5.3.

| Tiếng Việt | English |
|---|---|
| TÀI LIỆU PHÂN TÍCH NGHIỆP VỤ | BUSINESS ANALYSIS DOCUMENT |
| THÔNG TIN TÀI LIỆU | DOCUMENT INFORMATION |
| Phần 1 — Bối cảnh và vấn đề | Part 1 — Context and problem |
| 1.1. Giới thiệu doanh nghiệp khách hàng | 1.1. Customer overview |
| 1.2. Thực trạng và điểm đau | 1.2. Current state and pain points |
| 1.3. Mục tiêu dự án | 1.3. Project goals |
| Phần 2 — Tổng quan giải pháp | Part 2 — Solution overview |
| 2.1. Các mảng việc | 2.1. Work map |
| 2.2. Danh sách phân hệ tổng thể | 2.2. Subsystem list |
| 2.3. Một việc đi từ đầu đến báo cáo | 2.3. One job from start to the report |
| Phần 3 — Chi tiết từng phân hệ | Part 3 — Subsystem detail |
| Vấn đề hiện tại | Current problem |
| Cách xử lý | How the work changes |
| Việc chính | Main work |
| Việc trên hệ thống | Work on the system |
| Ai làm, thay cho việc gì | Who does it, instead of what |
| Hôm nay | Today |
| Khi có hệ thống | With the system |
| Lợi ích đạt được | Benefits |
| Phần 4 — Lợi ích tổng thể khi triển khai | Part 4 — Overall benefits |
| 4.1. So sánh trước và sau | 4.1. Before and after |
| 4.2. Nhóm lợi ích chiến lược | 4.2. Strategic benefits |
| Tăng năng suất lao động | Higher labor productivity |
| Minh bạch và kiểm soát | Transparency and control |
| Ra quyết định dựa trên dữ liệu | Decisions based on data |
| Tối ưu chi phí vận hành | Lower operating cost |
| Phần 5 — Phụ lục | Part 5 — Appendix |
| 5.1. Danh sách câu hỏi cần làm rõ | 5.1. Open questions |
| 5.2. Lịch sử thay đổi tài liệu | 5.2. Change log |
| 5.3. Giải thích thuật ngữ | 5.3. Glossary |

### B.3. Mục không đưa vào tài liệu khảo sát

Cây mục bắt buộc là `BRD_Template_PhanTichNghiepVu.md`: thông tin tài liệu và Phần 1–5. Không thêm Tóm tắt điều hành, mục 1.4 Các bên liên quan, mục 2.4 Phạm vi.

Không tạo các mục sau trong bản nháp lẫn bản gửi khách:

| Cấm | Vì sao |
|-----|--------|
| Ngoài phạm vi / Out of scope | Tài liệu khảo sát này không chốt phần loại trừ |
| Giai đoạn sau / Future phases | Không cam kết giai đoạn tương lai |
| Quy tắc nghiệp vụ / Business rules | Không thuộc khung phân tích này |

Cột **Giai đoạn** ở bảng 2.2 vẫn có theo template. Chỉ điền khi brief hoặc câu trả lời khách đã cho căn cứ. Không mở mục riêng kể giai đoạn sau, và không ghi chú "không cam kết".

Bên liên quan giữ ở `domain_context.md` (nội bộ). Không sao sang bản khách.

---

## C. Embedded CSS (copy verbatim vào output)

Giống `templates/document-style.md` §3 — paste nguyên khối này trong `<style>`.

```css
/* ── Report layout ── */
.report-meta { color: #57606a; font-size: 0.95rem; line-height: 1.6; margin: 0 0 1.25rem; }
.report-meta strong { color: #24292f; }
.brd-subtitle { font-size: 1.05rem; color: #57606a; font-weight: 400; margin: -0.25rem 0 1.25rem; }
.deadline { color: #cf222e; font-weight: 700; }

/* ── Callouts ── */
.callout { border-left: 4px solid #0969da; background: #f6f8fa; padding: 12px 16px; margin: 1rem 0; border-radius: 0 6px 6px 0; font-size: 0.97rem; line-height: 1.55; }
.callout-success { border-left-color: #1a7f37; background: #f0fff4; }
.callout-warning { border-left-color: #bf8700; background: #fffbeb; }
.callout-danger  { border-left-color: #cf222e; background: #fff5f5; }
.callout-title   { font-weight: 700; margin-bottom: 6px; color: #24292f; }

/* ── Overall conclusion panel ── */
.conclusion-panel { border: 1px solid #c6e6c6; border-radius: 8px; overflow: hidden; margin: 1.5rem 0 2rem; box-shadow: 0 2px 10px rgba(26, 127, 55, 0.08); }
.conclusion-header { display: flex; align-items: center; gap: 10px; background: linear-gradient(180deg, #1a472a 0%, #216e3a 100%); color: #fff; padding: 12px 20px; font-weight: 700; font-size: 0.92rem; letter-spacing: 0.04em; text-transform: uppercase; }
.conclusion-header::before { content: "✓"; display: inline-flex; align-items: center; justify-content: center; width: 22px; height: 22px; background: rgba(255, 255, 255, 0.18); border-radius: 50%; font-size: 0.78rem; flex-shrink: 0; }
.conclusion-body { background: linear-gradient(180deg, #fafffe 0%, #f6fbf7 100%); padding: 18px 22px; }
.conclusion-lead { font-size: 1.02rem; line-height: 1.55; color: #1f2328; margin: 0; }

.stats-wrap { display: flex; flex-wrap: wrap; gap: 1.5rem; margin: 1rem 0; }
.stats-table { width: auto; font-size: 0.95rem; border-collapse: collapse; }
.stats-table th { background: #f6f8fa; font-weight: 600; text-align: left; padding: 6px 14px; border: 1px solid #d0d7de; }
.stats-table td { padding: 6px 14px; border: 1px solid #d0d7de; text-align: center; }

table { border-collapse: collapse; width: 100%; font-size: 0.92rem; margin: 0.75rem 0; }
th { background: #f6f8fa; font-weight: 600; text-align: left; }
th, td { border: 1px solid #d0d7de; padding: 6px 10px; vertical-align: top; }
code { font-size: 0.88em; background: #eff1f3; padding: 1px 5px; border-radius: 4px; }

.impact-table { width: 100%; table-layout: fixed; font-size: 0.85rem; line-height: 1.45; border-collapse: collapse; margin: 0.5rem 0 1.5rem; }
.impact-table th { background: #24292f; color: #fff; font-weight: 600; font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.02em; padding: 8px 6px; border: 1px solid #57606a; }
.impact-table td { border: 1px solid #d0d7de; padding: 7px 6px; vertical-align: top; word-wrap: break-word; }
.impact-table tr:nth-child(even) td { background: #f6f8fa; }

h2 { border-bottom: 1px solid #d0d7de; padding-bottom: 0.35em; margin-top: 2em; }
h3 { margin-top: 1.25em; color: #24292f; }
.change-box { background: #f6f8fa; border: 1px solid #d0d7de; border-radius: 6px; padding: 12px 16px; margin: 10px 0; font-size: 0.95rem; line-height: 1.55; }
.change-box h3 { margin: 0 0 8px; font-size: 1.02rem; }

.section-header { background: linear-gradient(135deg, #24292f 0%, #424a53 100%); color: #fff; padding: 12px 18px; border-radius: 6px; margin: 2.5rem 0 1.25rem; }
.section-header h2 { color: #fff; border: none; margin: 0; padding: 0; font-size: 1.12rem; }

.report-item, .test-case { border: 1px solid #b8c5d0; border-radius: 8px; margin: 2.25rem 0; padding: 0 20px 1.5rem; background: #fff; box-shadow: 0 2px 8px rgba(27, 31, 36, 0.07); }
.report-item-title, .test-case-title { margin: 0 -20px 1.25rem !important; padding: 14px 20px !important; background: linear-gradient(180deg, #eef3f7 0%, #e2eaf0 100%); color: #1f2328 !important; border: none !important; border-bottom: 1px solid #c5d0da !important; border-left: 5px solid #3d6b8a !important; border-radius: 8px 8px 0 0; font-size: 1.06rem !important; }
.item-badge, .tc-badge { display: inline-block; background: #3d6b8a; border: 1px solid #2f5570; color: #fff; padding: 3px 11px; border-radius: 4px; font-weight: 700; margin-right: 12px; font-size: 0.85em; }

.diagram-panel { border: 1px solid #c5d0da; border-radius: 8px; background: #fafbfc; padding: 16px 12px 8px; margin: 0 0 1.25rem; overflow-x: auto; }
.diagram-caption { font-size: 0.88rem; color: #57606a; text-align: center; margin: 0.75rem 0 0.5rem; font-style: italic; }
.diagram-panel--context { background: linear-gradient(180deg, #f8fbff 0%, #fffcf5 100%); border-color: #c5d0da; border-left: 4px solid #3d6b8a; }
.diagram-panel--flow { background: linear-gradient(180deg, #fafbfc 0%, #f6f8fa 100%); border-color: #c5d0da; border-left: 4px solid #424a53; }

.benefit-pillar { margin: 1.25rem 0; padding: 12px 16px; background: #f6f8fa; border-radius: 6px; border: 1px solid #d0d7de; }
.benefit-pillar h4 { margin: 0 0 8px; color: #24292f; }
```

---

## D.1. Mẫu hình (copy vào bản giao)

Mind map bọc như sau. Bảng thì ghi thẳng, không bọc `diagram-panel`.

1. `<p class="diagram-caption">Hình N — …</p>`
2. `<div class="diagram-panel diagram-panel--context">`
3. Fence mermaid, chỉ cú pháp `mindmap`
4. `</div>`

**Hình 1 — mục 1.2, bảng:**

| Bước | Ai | Đang làm bằng gì | Hệ quả |
|------|----|------------------|--------|
| 1 | Kinh doanh | Excel | Kho không thấy đơn ngay |
| 2 | Kho | Sổ giấy | Kế toán chờ chứng từ |
| 3 | Kế toán | Chờ giấy | Lãnh đạo chờ báo cáo |

**Hình 2 — mục 2.1, mind map.** Nhánh và lá lấy từ bảng 2.2 của chính dự án. Mẫu:

```mermaid
mindmap
  root((Điều hành công ty))
    Bán hàng
      Nhận đơn
      Theo dõi giao hàng
    Kho và sản xuất
      Xuất vật tư
      Theo dõi sản lượng
    Tiền và báo cáo
      Ghi nhận chi phí
      Lãnh đạo xem số
    Quy tắc chung
      Ai thuộc phòng nào
      Ai được duyệt
      Ai được xem số nào
```

**Hình 3 — mục 2.3, bảng.** Cùng việc đã kể ở Hình 1:

| Thứ tự | Bộ phận | Việc bàn giao |
|--------|---------|---------------|
| 1 | Kinh doanh | Nhận đơn của khách |
| 2 | Kho | Xuất hàng theo đơn |
| 3 | Kế toán | Ghi nhận tiền |
| 4 | Lãnh đạo | Xem báo cáo trong ngày |

**Mỗi phân hệ — bảng, không phải sơ đồ hai hộp:**

| Hôm nay | Khi có hệ thống |
|---------|-----------------|
| Kinh doanh ghi đơn trên Excel, kho đối chiếu tay | Kinh doanh tạo đơn, kho thấy hàng còn ngay |

**Map trong Phần 3 — chỉ khi mảng có từ ba nhóm.** Tâm là tên mảng việc. Mảng quy tắc chung dùng tâm dưới đây, không dùng chữ Nền tảng:

```mermaid
mindmap
  root((Quy tắc chung của công ty))
    Sơ đồ tổ chức
      Công ty, nhà máy
      Phòng ban
      Tổ, chuyền
      Chức danh
    Phê duyệt và nhắc việc
      Duyệt nhiều cấp
      Ủy quyền khi vắng
      Nhắc người đang giữ việc
    Ai được làm gì
      Mỗi người một danh tính riêng
      Ai được xem số của nhà máy nào
      Biết ai đã duyệt, ai đã sửa
      Việc từng chức danh được làm
```


---

## D. Skeleton output (bản giao khách — có style)

Skeleton này là **`locale: vi`**. Khi `locale: en`, dịch mọi tiêu đề và câu theo bảng §B.2. Không giữ tiêu đề song ngữ.

```markdown
# TÀI LIỆU PHÂN TÍCH NGHIỆP VỤ

Tài liệu này nói việc đang kẹt ở đâu và từng mảng việc gỡ việc đó ra sao.

<style>
/* Paste full CSS from section C */
</style>

## THÔNG TIN TÀI LIỆU

| Thông tin | Nội dung |
|---|---|
| Tên dự án | [TÊN DỰ ÁN] |
| Khách hàng | [TÊN CÔNG TY] |
| Lĩnh vực | [NGÀNH] |
| Phiên bản | v1.0 |
| Ngày lập | [DD/MM/YYYY] |
| Người lập | [TÊN NGƯỜI LẬP] |
| Trạng thái | Nháp |
| Mức độ bảo mật | Mật |

## Mục lục

- [Phần 1 — Bối cảnh và vấn đề](#phần-1--bối-cảnh-và-vấn-đề)
- [Phần 2 — Tổng quan giải pháp](#phần-2--tổng-quan-giải-pháp)
- [Phần 3 — Chi tiết từng phân hệ](#phần-3--chi-tiết-từng-phân-hệ)
- [Phần 4 — Lợi ích tổng thể khi triển khai](#phần-4--lợi-ích-tổng-thể-khi-triển-khai)
- [Phần 5 — Phụ lục](#phần-5--phụ-lục)

<div class="section-header"><h2 id="phần-1--bối-cảnh-và-vấn-đề">Phần 1 — Bối cảnh và vấn đề</h2></div>

### 1.1. Giới thiệu doanh nghiệp khách hàng

[3–5 câu: tên, ngành, quy mô, thị trường, địa bàn. Viết như đã hiểu khách trước khi đề xuất.]

### 1.2. Thực trạng và điểm đau

<p class="diagram-caption">Hình 1 — Ai đang làm gì, bằng công cụ gì</p>

| Bước | Ai | Đang làm bằng gì | Hệ quả |
|------|----|------------------|--------|
| 1 | [Kinh doanh] | [Excel] | [Kho không thấy đơn ngay] |

| # | Lĩnh vực | Vấn đề hiện tại |
|---|----------|-----------------|
| 1 | [Nhân sự] | [Vấn đề bằng lời khách, không thuật ngữ tin học] |

### 1.3. Mục tiêu dự án

- [Mục tiêu kinh doanh 1]
- [Mục tiêu kinh doanh 2]
- [Mục tiêu kinh doanh 3]

<div class="section-header"><h2 id="phần-2--tổng-quan-giải-pháp">Phần 2 — Tổng quan giải pháp</h2></div>

### 2.1. Các mảng việc

<p class="diagram-caption">Hình 2 — Các mảng việc của công ty</p>
<div class="diagram-panel diagram-panel--context">

```mermaid
mindmap
  root((Điều hành công ty))
    [Nhóm việc]
      [Việc ngắn]
```

</div>

### 2.2. Danh sách phân hệ tổng thể

| STT | Tên phân hệ | Mô tả một dòng | Nhóm | Giai đoạn |
|-----|-------------|----------------|------|-----------|
| 1 | [Tên] | [Mô tả] | [Nhóm] | [1 khi đã có căn cứ] |

Không thêm mục phạm vi, giai đoạn sau, hay quy tắc nghiệp vụ sau bảng này.

### 2.3. Một việc đi từ đầu đến báo cáo

<p class="diagram-caption">Hình 3 — Cùng việc ở Hình 1, đi qua từng bộ phận</p>

| Thứ tự | Bộ phận | Việc bàn giao |
|--------|---------|---------------|
| 1 | [Kinh doanh] | [Nhận đơn] |

<div class="section-header"><h2 id="phần-3--chi-tiết-từng-phân-hệ">Phần 3 — Chi tiết từng phân hệ</h2></div>

<div class="report-item">
<h2 class="report-item-title"><span class="item-badge">P1</span> [TÊN PHÂN HỆ]</h2>

<p class="diagram-caption">Hôm nay và khi có hệ thống</p>

| Hôm nay | Khi có hệ thống |
|---------|-----------------|
| [Ai đang làm gì, bằng công cụ gì] | [Ai làm gì trên hệ thống] |

<div class="callout callout-warning">
<div class="callout-title">Vấn đề hiện tại</div>
<p>[1 câu, chỉ khi bảng chưa nói hết]</p>
</div>

<div class="callout callout-success">
<div class="callout-title">Cách xử lý</div>
<p>[1 câu]</p>
</div>

<h4>Việc chính</h4>

| Việc trên hệ thống | Ai làm, thay cho việc gì |
|---|---|
| [Tạo đơn bán] | [Nhân viên lập đơn từ báo giá đã duyệt, không nhập lại trên Excel] |
| [Việc 2] | [Một câu: ai làm việc gì] |
| [Việc 3] | [Một câu: ai làm việc gì] |
| [Việc 4] | [Một câu: ai làm việc gì] |

<h4>Lợi ích đạt được</h4>

- [Lợi ích 1 — định lượng nếu có căn cứ, không thì cần xác nhận]
- [Lợi ích 2]
</div>

<!-- Lặp report-item P2, P3… đúng từng dòng bảng 2.2. Mỗi mục: bảng Hôm nay / Khi có hệ thống, việc chính, lợi ích. Mind map chỉ khi mảng có từ ba nhóm. Không heading 3.x.y. -->

<div class="section-header"><h2 id="phần-4--lợi-ích-tổng-thể-khi-triển-khai">Phần 4 — Lợi ích tổng thể khi triển khai</h2></div>

### 4.1. So sánh trước và sau

<table class="impact-table">
<thead>
<tr><th>Lĩnh vực</th><th>Trước khi có hệ thống</th><th>Sau khi có hệ thống</th></tr>
</thead>
<tbody>
<tr><td>[Lĩnh vực]</td><td>[Thực trạng]</td><td>[Cải thiện]</td></tr>
</tbody>
</table>

### 4.2. Nhóm lợi ích chiến lược

<div class="benefit-pillar">
<h4>Tăng năng suất lao động</h4>
<p>[Tối đa 2 câu: việc thủ công nào được thay, tiết kiệm ở đâu.]</p>
</div>

<div class="benefit-pillar">
<h4>Minh bạch và kiểm soát</h4>
<p>[Tối đa 2 câu.]</p>
</div>

<div class="benefit-pillar">
<h4>Ra quyết định dựa trên dữ liệu</h4>
<p>[Tối đa 2 câu.]</p>
</div>

<div class="benefit-pillar">
<h4>Tối ưu chi phí vận hành</h4>
<p>[Tối đa 2 câu.]</p>
</div>

<div class="section-header"><h2 id="phần-5--phụ-lục">Phần 5 — Phụ lục</h2></div>

### 5.1. Danh sách câu hỏi cần làm rõ

| # | Câu hỏi | Người trả lời | Hạn trả lời |
|---|---------|---------------|-------------|
| 1 | [Câu hỏi] | [Bộ phận khách] | [Ngày] |

### 5.2. Lịch sử thay đổi tài liệu

| Phiên bản | Ngày | Người thay đổi | Nội dung thay đổi |
|-----------|------|----------------|-------------------|
| v1.0 | [DD/MM/YYYY] | [Tên] | Tạo mới tài liệu |

### 5.3. Giải thích thuật ngữ

| Thuật ngữ | Giải thích |
|-----------|------------|
| [BOM] | [Danh mục nguyên vật liệu của một sản phẩm] |

Chỉ đưa thuật ngữ chuyên môn thực sự xuất hiện trong tài liệu, khi không có cách nói tiếng Việt tự nhiên. Trong thân bài viết "báo cáo trong ngày", "màn hình tổng quan". Không đưa In Scope, Out of Scope, Go-live, Phase, Realtime, Dashboard vào bảng này.

---

<p><em>Tài liệu do [CÔNG TY PHÁT TRIỂN] lập từ thông tin thu thập với khách hàng. Nội dung mật — không chia sẻ ra ngoài.</em></p>
```

**Bản nháp nội bộ (`business_overview_draft.md`):** cùng cây mục Phần 1–5 và cùng `locale`; có thể bỏ `<style>`. Thêm ở cuối, không gửi khách: ma trận truy vết và ghi chú khi làm lại. Writer bước W áp dụng mục C/D, §B.1, §B.2, §B.3.

---

## E. Checklist giao khách

- [ ] `<style>` đầy đủ mục C
- [ ] Mục lục và `section-header` cho Phần 1–5
- [ ] Đúng cây Phần 1–5: thông tin tài liệu, 1.1–1.3, 2.1–2.3, 3.x (bảng Hôm nay / Khi có hệ thống và bảng việc chính), 4.1–4.2, 5.1–5.3
- [ ] Không có Tóm tắt điều hành, 1.4 Các bên liên quan, 2.4 Phạm vi
- [ ] Không có Ngoài phạm vi / Out of scope, Giai đoạn sau / Future phases, Quy tắc nghiệp vụ / Business rules
- [ ] **Hình (B.1):** Hình 1 và Hình 3 là bảng bàn giao; Hình 2 là một `mindmap`; mỗi phân hệ có bảng Hôm nay | Khi có hệ thống; mind map Phần 3 chỉ khi có từ ba nhóm. Không flowchart, subgraph, tầng nền tảng kỹ thuật. Đoạn văn ≤2 câu (trừ 1.1: 3–5 câu)
- [ ] Mỗi phân hệ có bảng Việc trên hệ thống | Ai làm, thay cho việc gì (khoảng 4–7 dòng, một câu mỗi dòng). Không mục con 3.x.y. Không mô tả màn hình, API hay module kỹ thuật
- [ ] `locale: vi` — không câu trộn Anh–Việt; thuật ngữ chuyên môn có ở 5.3. `locale: en` — toàn văn tiếng Anh
- [ ] Bảng trước/sau dùng `impact-table`
- [ ] Không còn chỗ trống vô tình
