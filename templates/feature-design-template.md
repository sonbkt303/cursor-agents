# Feature Design Template

Khung bản **thiết kế một feature** trong một phân hệ. Dùng cho `module-design-orchestrator`.

Một file cho một nhóm chức năng ở mục 4.1 mà user chọn `in_scope`. Node bên trong nhóm nằm trong file này.

**Dùng bởi:** `writer-agent` khi ghi `features/<id>/feature.md`. `<id>` là thư mục tiếng Anh đã khóa trên job (`features/auth/feature.md`). `architecture-agent` viết `features/<id>/feature_draft.md` theo cùng các mục, chưa gắn CSS.

---

## A. Khởi động

File này không tự chạy pipeline. Pipeline và cách chọn feature: [`templates/module-overview-template.md`](module-overview-template.md) §A.

Sau khi file này được chốt và UI preview của feature đã được duyệt hoặc bỏ qua, nếu `features/<id>/test_scenarios.md` chưa có, pipeline hỏi user có viết test case không. Đó là bước cuối. Khung file đó là [`templates/test-scenarios-template.md`](test-scenarios-template.md). File design này không chứa kịch bản test.

---

## B. Quy tắc Writer

### B.1. Nguồn

| Nội dung | Nguồn | Bản này |
|----------|--------|---------|
| Nhóm chức năng và việc bên trong nhóm | Technical overview mục 4.1 | Đúng một nhóm. Không kéo nhóm kế bên vào |
| Nền tảng | `A-foundation/platform_decisions.md` | Trích mọi ID đã accepted. Bỏ ID frontend khi nhóm đó deferred. Không chép giá trị đã chọn |
| Hợp đồng JSON | `A-foundation/api_contract.md` khi accepted | Trích file cho success, error, mã dùng chung, pagination. Không bịa envelope thứ hai |
| Quyết định của phân hệ | `module_overview.md` mục 3 | Trích ID. Không chép giá trị đã chọn |
| Chủ bảng, ER logic | `module_overview.md` | Bảng trong file này phải có trên mục lục của overview |
| Cột, khóa, chỉ mục | Draft đã duyệt | Chỉ bảng do feature này sở hữu |

### B.2. Mục bắt buộc

Tóm tắt và Mục 1–6 luôn có. Không có mục ước lượng công việc. Không có mã triển khai.

### B.3. Hình

- Luồng là Mermaid `flowchart` hoặc `sequenceDiagram`, bọc `diagram-caption` + `diagram-panel diagram-panel--flow`
- Schema là Mermaid `erDiagram` có khóa, bọc `diagram-panel diagram-panel--context`
- Sau ER: bảng cột (tên, kiểu, khóa, rỗng được không, ghi chú) và bảng chỉ mục
- Nhãn trong sơ đồ viết tiếng Anh: node, participant, entity, field, cạnh, tiêu đề subgraph. Caption và đoạn quanh sơ đồ theo `locale`
- Giữ đủ node và giữ nguyên nội dung nhãn. Chỉnh kích thước cho vừa một khung nhìn theo `document-style.md` §5. Không đặt trần số node và không rút chữ để vừa khung. Chữ trong khối phải hiện đủ. Nhãn dài thì xuống dòng bằng `<br/>`, nới `wrappingWidth` và `padding`. Chỉ giảm cỡ chữ khi khối đã rộng hết panel
- Sơ đồ ER theo §5: bắt đầu 10px, `entityPadding` ít nhất 10, `minEntityWidth` theo cột dài nhất và tối thiểu 160. Giữ đủ cột. Cột dài thì nới khối trước, rồi mới giảm cỡ chữ, không dưới 9px. Không cắt chữ trong khối
- Bảng cột, bảng chỉ mục và bảng khóa ngoại là `<table class="schema-table">`. Không dùng bảng markdown cho ba bảng này

### B.4. Ngôn ngữ

Văn xuôi theo `locale` của job. `vi`: văn tiếng Việt. `en`: cùng cây mục bằng tiếng Anh. Chưa quyết định: `chưa chốt` hoặc `not decided`. Nhãn sơ đồ kỹ thuật luôn tiếng Anh, kể cả khi `locale` là `vi` (mục B.3).

### B.5. Phần chỉ có trong draft

Writer không đưa sang bản giao: thông tin bản nháp, mâu thuẫn nguồn, bảng giả định, xử lý feedback. Envelope nằm ở `skills/module-design-orchestrator/references/pipeline/role-output-contract.md`, mục **Draft envelope (A)**.

---

## C. CSS

Không có CSS riêng. Writer dán `templates/document-style.md` §3.

---

## D. Skeleton bản giao

    # {{MXX}} — {{FEATURE}}

    <style>
    /* document-style.md §3 */
    </style>

    <p class="report-meta">
      <strong>Version:</strong> 0.1 &nbsp;|&nbsp;
      <strong>Status:</strong> Draft — thiết kế feature &nbsp;|&nbsp;
      <strong>Audience:</strong> Tech lead, người implement &nbsp;|&nbsp;
      <strong>Last updated:</strong> {{DATE}} &nbsp;|&nbsp;
      <strong>Phân hệ:</strong> {{MXX}} <code>{{SLUG}}</code> &nbsp;|&nbsp;
      <strong>Feature:</strong> <code>{{FEATURE_ID}}</code>
    </p>

    ## Mục lục

    - [Tóm tắt](#tom-tat)
    - [1. Nguồn](#s1)
    - [2. Luồng](#s2)
    - [3. Hợp đồng](#s3)
    - [4. Dữ liệu vật lý](#s4)
    - [5. Quyết định riêng](#s5)
    - [6. Vận hành](#s6)

    ## Tóm tắt

    Một conclusion-panel: feature này làm gì trong phân hệ, và việc nào nó không làm (nhóm 4.1 khác).

    ## Mục 1 — Nguồn

    Đúng một nhóm 4.1. Liên kết tới overview của phân hệ và tới mục technical overview.
    Một dòng ID platform đã accepted. Bỏ ID frontend khi nhóm đó deferred. Không chép giá trị đã chọn.
    Bảng việc: node trong nhóm, một câu cho mỗi node.

    ## Mục 2 — Luồng

    Hình 2.1: luồng chính của nhóm này. Nhãn trong hình là tiếng Anh.
    Một đoạn lỗi thường gặp trên luồng đó (từ chối, hết hạn, mất phụ thuộc).

    ## Mục 3 — Hợp đồng

    Bảng API hoặc thao tác: tên, ai gọi, đầu vào, đầu ra. Khi `api_contract.md` đã accepted, success và error theo file đó. Mã lỗi riêng feature dùng quy tắc mã trong file đó. Không bịa envelope thứ hai.
    Bảng sự kiện: tên, khi nào phát, ai nhận. Để trống có một dòng «không phát sự kiện» khi nhóm không phát.

    ## Mục 4 — Dữ liệu vật lý

    Hình 4.1: erDiagram các bảng feature này sở hữu, có khóa. Nhãn tiếng Anh. Init ở `document-style.md` §5. Chữ trong khối không bị cắt. Nhãn hoặc cột dài thì nới khối hoặc giảm cỡ chữ theo §5, không rút chữ.
    Bảng cột, bảng chỉ mục, bảng khóa ngoại: `<table class="schema-table">`.
    Khóa ngoại sang feature khác: bảng nguồn, cột, bảng đích, feature đích.
    Không tạo bảng cho feature hoãn.

    ## Mục 5 — Quyết định riêng

    Bảng: ID, quyết định, đã chọn, phương án loại, vì sao.
    Chỉ việc riêng feature này, mà platform và mục 3 của overview chưa chốt.
    Không có dòng infra, database, runtime, framework backend, kiểu API, cơ chế xác thực, frontend, hoặc một dòng đã có ở mục 3 của overview. Không có envelope JSON khi `api_contract.md` đã accepted.
    Nhắc một dòng đã chốt bằng ID. Không chép giá trị đã chọn.

    ## Mục 6 — Vận hành

    Khi feature đụng danh tính hoặc quyền: ranh giới tin cậy, bí mật nằm ở đâu, điều gì bị từ chối.
    Feature khác: một câu trỏ tới feature sở hữu danh tính, cộng cách phát hiện lỗi và cách lui lại.

---

## E. Checklist trước khi ghi file

- [ ] Đúng một nhóm 4.1 và nhóm đó là `in_scope`
- [ ] File nằm tại `features/<id>/feature.md`, `<id>` là thư mục tiếng Anh trên job
- [ ] Node trong nhóm có mặt ở mục 1
- [ ] Mọi bảng ở mục 4 có trên mục lục của module overview
- [ ] Không có cột của bảng thuộc feature khác
- [ ] Quyết định riêng không lặp mục 3 của overview, không chép giá trị `P-*` hoặc mục 3, và không mâu thuẫn platform decisions
- [ ] Khi `api_contract.md` đã accepted, success và error trích file đó, không bịa envelope thứ hai
- [ ] Feature đụng danh tính hoặc quyền có ranh giới tin cậy ở mục 6
- [ ] Đã bỏ các mục chỉ dành cho draft
- [ ] CSS §3 document-style đã dán
- [ ] `locale` đúng job cho văn xuôi. Nhãn sơ đồ tiếng Anh, kích thước theo `document-style.md` §5, không cắt node hay chữ
- [ ] Sơ đồ ER dùng init gọn §5. Bảng cột, chỉ mục và khóa ngoại là `schema-table`
