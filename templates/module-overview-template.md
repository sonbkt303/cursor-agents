# Module Overview Template

Khung bản **tổng quan một phân hệ** sau technical overview. Dùng cho `module-design-orchestrator`.

Một file cho một `Mxx`. Danh mục feature lấy từ mục 4.1 của phân hệ đó. Không chép phân hệ từ `example/technical-overview.md`.

**Dùng bởi:** `writer-agent` khi ghi `module_overview.md` từ draft đã duyệt. `architecture-agent` viết draft theo cùng các mục, chưa gắn CSS.

---

## A. Khởi động pipeline — copy prompt

```text
Use module-design-orchestrator.
Execution mode: interactive
Technical overview: artifacts/02-technical-overview/technical_overview.md
Output dir: artifacts/03-modules
```

---

## B. Quy tắc Writer

### B.1. Nguồn

| Nội dung | Nguồn | Bản này |
|----------|--------|---------|
| Mục tiêu, quy trình, vai trò | `business_overview.md` | Liên kết. Không chép đoạn |
| Mã `Mxx`, slug, phụ thuộc, nhóm 4.1 | `technical_overview.md` + `decisions.md` | Giữ nguyên. Không thêm bớt nhóm |
| Runtime, database, kiểu API, xác thực, và dòng hợp đồng đã accepted | `A-foundation/platform_decisions.md` | Trích ID dòng đã `accepted`. Không chép giá trị đã chọn. Không chọn lại |
| Quyết định dùng chung trong phân hệ | Draft đã duyệt | Mục 3. Tham số của dòng platform, hoặc lựa chọn mà từ hai feature cùng dùng |
| Cột, khóa, chỉ mục | `features/<id>/feature.md` | Không chép. Mục lục chỉ ghi tên bảng và feature sở hữu |
| Thực thể của feature hoãn | Draft đã duyệt | Tên và quan hệ. Không có cột, không có quyết định |

Mâu thuẫn với business overview hoặc technical overview: không tự sửa trong file này.

### B.2. Mục bắt buộc

| Mục | Khi nào |
|-----|---------|
| Tóm tắt, Mục 1, 2, 3, 4, 5 | Luôn có |
| Cột của bảng | Không đưa vào file này |
| File feature của nhóm hoãn | Không tạo |

### B.3. Hình

- Sơ đồ ranh giới là Mermaid `flowchart`. Sơ đồ dữ liệu là Mermaid `erDiagram`
- Bọc `diagram-caption` + `diagram-panel diagram-panel--context` (ranh giới) hoặc `diagram-panel--flow` (ER)
- Trong hình ranh giới chỉ ghi **tên** phân hệ láng giềng bằng tiếng Anh (slug hoặc tên ngắn đã có trên job). Mã `Mxx` ở bảng và tiêu đề. Tên tiếng Việt, nếu có, nằm ở bảng và văn xuôi
- Thực thể hoãn có hậu tố `(deferred)` trên sơ đồ. Không kê khai thuộc tính
- Nhãn node, entity, field, cạnh và tiêu đề subgraph là tiếng Anh. Caption theo `locale`
- Giữ đủ node và giữ nguyên nội dung nhãn. Chỉnh kích thước cho vừa một khung nhìn theo `document-style.md` §5. Không đặt trần số node và không rút chữ để vừa khung. Chữ trong khối phải hiện đủ. Nhãn dài thì nới khối hoặc giảm cỡ chữ theo §5
- Sơ đồ dữ liệu dùng init ER ở §5 (chữ 10px, `entityPadding` ít nhất 10, `minEntityWidth` theo cột dài nhất, tối thiểu 160). Giữ đủ thực thể. Không cắt chữ trong khối
- Bảng thực thể và bảng mục lục ở mục 4 là `<table class="schema-table">`. Không dùng bảng markdown cho hai bảng này

### B.4. Ngôn ngữ

Văn xuôi theo `locale` của job. `vi`: văn tiếng Việt, không trộn câu Anh–Việt. `en`: cùng cây mục bằng tiếng Anh. Chưa quyết định: `chưa chốt` hoặc `not decided`. Nhãn sơ đồ kỹ thuật luôn tiếng Anh (mục B.3).

### B.5. Phần chỉ có trong draft

Writer không đưa sang bản giao: thông tin bản nháp, mâu thuẫn nguồn, bảng giả định, xử lý feedback.

Thứ tự các phần đó nằm ở `skills/module-design-orchestrator/references/pipeline/role-output-contract.md`, mục **Draft envelope (A)**.

---

## C. CSS bổ sung (dán sau CSS của `templates/document-style.md` §3)

```css
.tag-ok, .tag-skip {
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 1px 8px;
  border-radius: 10px;
  margin-right: 4px;
}
.tag-ok { background: #dafbe1; color: #1a7f37; border: 1px solid #4ac26b; }
.tag-skip { background: #fff8c5; color: #7d4e00; border: 1px solid #d4a72c; }
```

`tag-ok` = đang làm. `tag-skip` = hoãn.

---

## D. Skeleton bản giao

Thay chỗ `{{…}}` từ draft. Một dòng catalog cho mỗi nhóm 4.1. Bỏ link feature khi trạng thái là hoãn.

    # {{MXX}} — {{NAME}}

    <style>
    /* document-style.md §3, rồi CSS §C của file này */
    </style>

    <p class="report-meta">
      <strong>Version:</strong> 0.1 &nbsp;|&nbsp;
      <strong>Status:</strong> Draft — thiết kế phân hệ &nbsp;|&nbsp;
      <strong>Audience:</strong> Kiến trúc sư, tech lead &nbsp;|&nbsp;
      <strong>Last updated:</strong> {{DATE}} &nbsp;|&nbsp;
      <strong>Phân hệ:</strong> {{MXX}} <code>{{SLUG}}</code>
    </p>

    ## Mục lục

    - [Tóm tắt](#tom-tat)
    - [1. Phạm vi](#s1)
    - [2. Ranh giới](#s2)
    - [3. Quyết định của phân hệ](#s3)
    - [4. Dữ liệu logic](#s4)
    - [5. Feature](#s5)

    ## Tóm tắt

    Bảng đếm: số nhóm 4.1, số đang làm, số hoãn, số thực thể.
    Một conclusion-panel: phân hệ này sở hữu gì và gọi gì từ láng giềng.
    Dòng nền tảng: trích mọi ID platform đã accepted. Bỏ ID frontend khi nhóm đó deferred. Không chép giá trị đã chọn và không chọn lại. Khi `api_contract.md` đã accepted, trích file đó cho envelope và pagination. Không chép JSON.

    ## Mục 1 — Phạm vi

    Bảng: Feature, id tiếng Anh, trạng thái (đang làm | hoãn), đụng danh tính hoặc quyền (có | không), file.
    Ba liên kết: business overview (mục 3.x), technical overview (mục 4.1 của {{MXX}}), `A-foundation/platform_decisions.md`.

    ## Mục 2 — Ranh giới

    Việc phân hệ sở hữu. Việc phân hệ gọi từ phân hệ khác. Láng giềng chỉ những tên có trong mục 4 của technical overview.
    Hình 2.1: flowchart. Phụ thuộc một chiều. Chiều ngược là mũi tên đứt nét. Nhãn tiếng Anh.

    ## Mục 3 — Quyết định của phân hệ

    Bảng: ID, quyết định, đã chọn, phương án loại, vì sao.
    Mỗi dòng là cách phân hệ này áp dụng một dòng platform đã chốt, hoặc một lựa chọn mà từ hai feature trong phân hệ cùng dùng.
    Ví dụ khi platform đã chốt JWT: thuật toán ký, thời hạn access, thời hạn refresh, nơi giữ khóa. Ví dụ băm mật khẩu khi hai feature cùng dùng một thuật toán.
    Không chọn lại runtime, database, kiểu API, hoặc cơ chế xác thực. Không chép giá trị của dòng `P-*` vào bảng này.
    Quyết định chỉ một feature dùng thì nằm ở `features/<id>/feature.md`. Feature đó trích ID dòng này, không chép giá trị đã chọn.
    Feature hoãn không có dòng ở bảng này.

    ## Mục 4 — Dữ liệu logic

    Hình 4.1: erDiagram. Mọi nhóm 4.1 có ít nhất một thực thể. Thực thể hoãn không có thuộc tính; trên sơ đồ hậu tố là `(deferred)`. Nhãn tiếng Anh. Init ở `document-style.md` §5. Chữ trong khối không bị cắt. Nhãn hoặc cột dài thì nới khối hoặc giảm cỡ chữ theo §5, không rút chữ.
    Bảng thực thể và bảng mục lục: `<table class="schema-table">`. Cột: Thực thể, feature sở hữu, trạng thái, ghi chú. Mục lục: Bảng, feature sở hữu, trạng thái. Chỉ bảng của feature đang làm. Không có cột của bảng.

    ## Mục 5 — Feature

    Mỗi feature đang làm: một `report-item`, một câu việc của nhóm, liên kết tương đối tới `features/<id>/feature.md`. `<id>` là thư mục tiếng Anh trên job.
    Feature hoãn: một dòng trong bảng, không có liên kết file.

---

## E. Checklist trước khi ghi file

- [ ] Mỗi nhóm 4.1 của phân hệ này có một dòng mục 1
- [ ] Không có nhóm ngoài mục 4.1
- [ ] Nền tảng trích ID các dòng accepted, không chép giá trị đã chọn vào mục 3
- [ ] Mục 3 chỉ có tham số của dòng platform, hoặc quyết định dùng từ hai feature trở lên, mỗi dòng có một phương án loại
- [ ] ER có thực thể hoãn và thực thể đó không có cột
- [ ] Mục lục bảng khớp schema các file feature đang làm
- [ ] Mỗi bảng có một feature sở hữu
- [ ] Không có thư mục cho feature hoãn
- [ ] Đã bỏ các mục chỉ dành cho draft
- [ ] CSS §3 document-style và §C đã dán
- [ ] `locale` đúng job cho văn xuôi. Nhãn sơ đồ tiếng Anh, kích thước theo `document-style.md` §5, không cắt node hay chữ
- [ ] Sơ đồ dữ liệu dùng init ER gọn §5. Bảng mục 4 là `schema-table`
