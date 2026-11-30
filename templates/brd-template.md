# BRD Template — Phân tích nghiệp vụ

**Một file duy nhất** cho pipeline `@business-discovery-orchestrator`: brief copy-paste, quy tắc viết, **CSS** (cùng họ `document-style.md`), và skeleton BRD có style cho khách hàng.

**Used by:** `writer-agent` (bước W), `ba-agent` (cấu trúc draft), `business-discovery-orchestrator`.

---

## A. Khởi động pipeline — copy prompt

```text
@business-discovery-orchestrator
Use business-discovery-orchestrator.

Execution mode: interactive
Template: templates/brd-template.md
Score threshold: 75
Output dir: artifacts/business-discovery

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

In scope: [...]
Out of scope: [...]
Constraints: [...]
Priority (Phase 1): [...]
```

User gates: form chọn đáp án — [`user-question-pack.md`](../skills/business-discovery-orchestrator/references/pipeline/user-question-pack.md).

Manifest: skill tạo `job.yaml` trong `output_dir` — [`artifacts/README.md`](../artifacts/README.md).

---

## B. Khi nào dùng & quy tắc Writer

| | |
|---|---|
| **Audience** | Lãnh đạo, chủ đầu tư, trưởng nghiệp vụ — không jargon IT |
| **Input** | `business_overview_draft.md`, `domain_context.md`, brief, BLOCKING answers |
| **Output** | `artifacts/business-discovery/business_overview.md` |

### B.1. Visual-first (SSoT cho `business_overview.md`)

**Mục tiêu:** đọc lướt 5 phút vẫn nắm được vấn đề, phân hệ và lợi ích — **mô hình hóa trước, chữ sau**.

| Nguyên tắc | Quy tắc |
|------------|---------|
| **Tỷ lệ** | ≥ **60%** khối nội dung là sơ đồ (`diagram-panel` + Mermaid), bảng, `stats-wrap`, `impact-table`; ≤ **40%** đoạn văn / bullet dài |
| **Đoạn văn** | Tối đa **2 câu** mỗi subsection; không đoạn >4 dòng. Ưu tiên **bảng 1 dòng** thay bullet dài |
| **Callout** | Mỗi `callout` trong Phần 3: **1 câu** (hoặc bảng 2 cột Trước/Sau 1 dòng) — không lặp nội dung sơ đồ |
| **Mermaid** | Bản giao khách dùng **Mermaid** trong `diagram-panel` — không giao ASCII thuần trong `<pre>` (draft BA có thể ASCII) |
| **Đánh số hình** | `diagram-caption`: Hình 1, Hình 2, …; Phần 3: Hình 3.1, 3.2, … theo badge Pn |

**Sơ đồ tối thiểu (final):**

| # | Vị trí | Loại gợi ý |
|---|--------|------------|
| H1 | 1.4 Các bên liên quan | `mindmap` hoặc `flowchart` stakeholder |
| H2 | 1.2 (tuỳ chọn) | `quadrantChart` / bảng pain — hoặc heatmap bảng (đã có) |
| H3 | 2.1 Phân hệ | `flowchart` / `graph` khối nghiệp vụ + liên kết |
| H4 | 2.3 Luồng tổng thể | `flowchart` lane (bộ phận) hoặc `sequenceDiagram` |
| H5+ | Mỗi `report-item` Pn | Luồng AS-IS → TO-BE hoặc capability mini-flow |
| H* | 4.1 (tuỳ chọn) | Timeline / flow “trước–sau” nếu không đủ từ `impact-table` |

**Writer:**

1. Copy **toàn bộ CSS** mục **C** vào `<style>` đầu file output.
2. Điền skeleton **D** — ưu tiên khối trong **D.1** (mẫu Mermaid); dùng `section-header`, `report-item`, `callout`, `conclusion-panel`, `diagram-panel`, `impact-table`.
3. Không đưa mục A/B/C/E vào bản giao khách.
4. Thiếu số liệu → `[cần xác nhận]`.
5. Mỗi dòng bảng phân hệ (2.2) = một `report-item` Phần 3 (`item-badge` P1, P2, …) **kèm ít nhất một sơ đồ**.
6. `business_overview_draft.md` traceability — **không** copy sang bản khách.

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

## D.1. Mẫu khối Mermaid (copy vào `diagram-panel`)

**Cấu trúc HTML + Mermaid (trong `business_overview.md`):**

1. `<p class="diagram-caption">Hình N — …</p>`
2. `<div class="diagram-panel diagram-panel--context|flow">`
3. Fence ` ```mermaid ` … ` ``` ` (nội dung sơ đồ)
4. `</div>`

**Ví dụ nội dung Mermaid — phân hệ (Hình 2):**

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'primaryColor': '#e8f0fe', 'primaryTextColor': '#1f2328', 'lineColor': '#57606a'}}}%%
flowchart TB
  subgraph CORE["Nghiệp vụ lõi"]
    A[Đơn hàng]
    B[Kho]
  end
  subgraph SUPPORT["Hỗ trợ"]
    C[Báo cáo]
  end
  A --> B --> C
```

**Ví dụ — luồng phân hệ Pn (Hình 3.x):**

```mermaid
flowchart LR
  subgraph ASIS["Hiện tại"]
    x1[Thủ công] --> x2[Sai lệch]
  end
  subgraph TOBE["Đề xuất"]
    y1[Tự động] --> y2[Đối soát]
  end
  ASIS -.-> TOBE
```

---

## D. Skeleton output (bản giao khách — có style)

```markdown
# Tài liệu phân tích nghiệp vụ (BRD)

<style>
/* Paste full CSS from section C */
</style>

<p class="brd-subtitle">Business Requirements Document</p>

<p class="report-meta">
  <strong>Dự án:</strong> [TÊN DỰ ÁN] &nbsp;|&nbsp;
  <strong>Khách hàng:</strong> [TÊN CÔNG TY] &nbsp;|&nbsp;
  <strong>Phiên bản:</strong> v1.0 &nbsp;|&nbsp;
  <strong>Trạng thái:</strong> Draft &nbsp;|&nbsp;
  <strong>Ngày lập:</strong> DD/MM/YYYY &nbsp;|&nbsp;
  <strong>Bảo mật:</strong> Confidential
</p>

## Mục lục

- [Tóm tắt điều hành](#tóm-tắt-điều-hành)
- [Phần 1 — Bối cảnh & vấn đề](#phần-1--bối-cảnh--vấn-đề)
- [Phần 2 — Tổng quan giải pháp](#phần-2--tổng-quan-giải-pháp)
- [Phần 3 — Chi tiết phân hệ](#phần-3--chi-tiết-phân-hệ)
- [Phần 4 — Lợi ích tổng thể](#phần-4--lợi-ích-tổng-thể)
- [Phần 5 — Phụ lục](#phần-5--phụ-lục)

## Tóm tắt điều hành

<div class="stats-wrap">
<table class="stats-table">
<tr><th>Chỉ số</th><th>Giá trị</th></tr>
<tr><td>Số phân hệ đề xuất</td><td>[n]</td></tr>
<tr><td>Phase 1 (MVP)</td><td>[tóm tắt]</td></tr>
<tr><td>Pain point chính</td><td>[1 dòng]</td></tr>
</table>
</div>

<div class="conclusion-panel">
  <div class="conclusion-header">Đề xuất tóm tắt</div>
  <div class="conclusion-body">
    <p class="conclusion-lead">[Tối đa 2 câu — vấn đề + hướng giải pháp. Chi tiết nằm ở sơ đồ Phần 2–3.]</p>
  </div>
</div>

<div class="change-box">
<h3>Cách đọc tài liệu</h3>
<p><strong>Sơ đồ → bảng → 1 dòng chú thích.</strong> Phần 1–2: bối cảnh & phân hệ; Phần 3: từng phân hệ (mỗi khối có hình); Phần 4–5: so sánh & phụ lục.</p>
</div>

<div class="section-header"><h2 id="phần-1--bối-cảnh--vấn-đề">Phần 1 — Bối cảnh & vấn đề</h2></div>

### 1.1. Giới thiệu doanh nghiệp khách hàng

| Khía cạnh | Tóm tắt |
|-----------|---------|
| Ngành / quy mô | [1 dòng] |
| Mô hình vận hành | [1 dòng] |
| Hệ thống hiện tại | [1 dòng] |

### 1.2. Thực trạng & điểm đau

| # | Lĩnh vực | Vấn đề hiện tại |
|---|----------|-----------------|
| 1 | ... | ... |

### 1.3. Mục tiêu dự án

| # | Mục tiêu | Chỉ số / kỳ vọng |
|---|----------|------------------|
| 1 | ... | [cần xác nhận] |

### 1.4. Các bên liên quan

<p class="diagram-caption">Hình 1 — Các bên liên quan</p>
<div class="diagram-panel diagram-panel--context">
<!-- Mermaid mindmap hoặc flowchart — xem D.1 -->
</div>

| Vai trò | Mối quan tâm chính |
|---------|-------------------|
| ... | ... |

<div class="section-header"><h2 id="phần-2--tổng-quan-giải-pháp">Phần 2 — Tổng quan giải pháp</h2></div>

### 2.1. Sơ đồ phân hệ

<p class="diagram-caption">Hình 2 — Tổng quan phân hệ (khung nghiệp vụ)</p>
<div class="diagram-panel diagram-panel--context">
<!-- Mermaid flowchart TB — các khối = hàng bảng 2.2 -->
</div>

### 2.2. Danh sách phân hệ

| STT | Tên phân hệ | Mô tả | Nhóm | Phase |
|-----|-------------|-------|------|-------|
| 1 | ... | ... | ... | 1 |

### 2.3. Luồng dữ liệu tổng thể

<p class="diagram-caption">Hình 3 — Luồng nghiệp vụ tổng quát</p>
<div class="diagram-panel diagram-panel--flow">
<!-- Mermaid flowchart LR hoặc sequenceDiagram — lane theo bộ phận -->
</div>

### 2.4. Phạm vi dự án

| | Nội dung |
|---|---|
| **In Scope** | ... |
| **Out of Scope** | ... |
| **Giả định** | ... |

<div class="section-header"><h2 id="phần-3--chi-tiết-phân-hệ">Phần 3 — Chi tiết từng phân hệ</h2></div>

<div class="report-item">
<h2 class="report-item-title"><span class="item-badge">P1</span> [TÊN PHÂN HỆ]</h2>

<p class="diagram-caption">Hình 3.1 — Luồng phân hệ P1</p>
<div class="diagram-panel diagram-panel--flow">
<!-- Mermaid AS-IS → TO-BE hoặc capability flow -->
</div>

<div class="callout callout-warning">
<div class="callout-title">Vấn đề hiện tại</div>
<p>[1 câu — không trùng nhãn trên sơ đồ]</p>
</div>

<div class="callout callout-success">
<div class="callout-title">Giải pháp hệ thống</div>
<p>[1 câu]</p>
</div>

<h4>Tính năng & lợi ích</h4>

| Tính năng | Lợi ích (1 dòng) |
|-----------|------------------|
| ... | ... |
</div>

<!-- Lặp report-item P2, P3… theo bảng 2.2 -->

<div class="section-header"><h2 id="phần-4--lợi-ích-tổng-thể">Phần 4 — Lợi ích tổng thể khi triển khai</h2></div>

### 4.1. So sánh Trước / Sau

<table class="impact-table">
<thead>
<tr><th>Lĩnh vực</th><th>Trước</th><th>Sau</th></tr>
</thead>
<tbody>
<tr><td>...</td><td>...</td><td>...</td></tr>
</tbody>
</table>

### 4.2. Lợi ích chiến lược

| Trụ cột | Tác động (1 dòng) |
|---------|-------------------|
| 🚀 Năng suất | ... |
| 🎯 Minh bạch | ... |
| 📊 Dữ liệu | ... |
| 💰 Chi phí | ... |

<div class="section-header"><h2 id="phần-5--phụ-lục">Phần 5 — Phụ lục</h2></div>

### 5.1. Câu hỏi cần làm rõ

| # | Câu hỏi | Người trả lời | Deadline |
|---|---------|---------------|----------|

### 5.2. Lịch sử thay đổi

| Phiên bản | Ngày | Người thay đổi | Nội dung |
|-----------|------|------------------|----------|

### 5.3. Glossary

| Thuật ngữ | Giải thích |
|-----------|------------|

---

<p><em>Tài liệu lập bởi [CÔNG TY PHÁT TRIỂN] — Confidential.</em></p>
```

**Draft nội bộ (`business_overview_draft.md`):** cùng **nội dung** Phần 1–5; ưu tiên khối ` ```mermaid ` + bảng (có thể bỏ `<style>` HTML). Writer bước W **bắt buộc** áp dụng style mục C/D và quy tắc **B.1 visual-first**.

---

## E. Checklist giao khách

- [ ] `<style>` đầy đủ mục C
- [ ] TOC + anchor; `section-header` cho Phần 1–5
- [ ] **Visual-first (B.1):** ≥4 sơ đồ Mermaid + mỗi Pn có ≥1 sơ đồ; không subsection prose >2 câu
- [ ] Mỗi phân hệ = `report-item` + badge Pn + bảng tính năng/lợi ích
- [ ] Bảng Trước/Sau dùng `impact-table`
- [ ] Không còn placeholder trống (trừ chủ ý)
- [ ] Rubric đạt & user đã chốt Writer