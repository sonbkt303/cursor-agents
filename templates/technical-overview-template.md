# Technical Overview Template

Khung bản **tổng quan kỹ thuật** sau business overview. Dùng cho `technical-overview-orchestrator`.

Bản đã điền để xem hình thức: `example/technical-overview.md`. Danh mục phân hệ trong ví dụ là của một dự án may mặc. Không chép mã hay tên phân hệ từ ví dụ sang dự án khác.

**Dùng bởi:** `writer-agent` khi ghi `technical_overview.md` từ draft đã duyệt. `solution-decomposition-agent` viết draft theo cùng các mục, chưa gắn CSS.

---

## A. Khởi động pipeline — copy prompt

```text
Use technical-overview-orchestrator.
Execution mode: interactive
Source: artifacts/01-business-discovery/business_overview.md
Output dir: artifacts/02-technical-overview
```

Thêm `Repo: <path>` khi cần mục 6. Không có `Repo` thì bản giao không có mục 6.

---

## B. Quy tắc Writer

### B.1. Nguồn

| Nội dung | Nguồn | Bản này |
|----------|--------|---------|
| Mục tiêu, quy trình, vai trò, điểm đau, danh sách phân hệ 2.2, việc trong 3.x | `business_overview.md` | Liên kết. Không chép đoạn. Không thêm bớt phân hệ |
| Mã `Mxx`, slug, khối, phụ thuộc, nhóm chức năng | Draft đã duyệt + `decisions.md` | Giữ nguyên |
| Số liệu prototype | Repo trong job, đã ghi trong draft | Giữ nhãn đã xác minh / chưa xác minh |

Mâu thuẫn với business overview: không tự sửa trong file này.

### B.2. Mục bắt buộc và mục có điều kiện

| Mục | Khi nào |
|-----|---------|
| Tóm tắt, Mục 1, 2, 3, 4, 4.1 | Luôn có |
| Mục 2 | Kiến trúc mục tiêu. Stack, cơ sở dữ liệu, kiểu API ghi **chưa chốt** |
| Mục 6 | Chỉ khi draft có mục 6 vì job có `repo_path` |
| API chi tiết, ER toàn hệ, ước lượng công việc | Không đưa vào file này |

### B.3. Hình

- Sơ đồ là Mermaid `flowchart`, có `subgraph` khi là cấu trúc trong một phân hệ
- Bọc `diagram-caption` + `diagram-panel diagram-panel--context` (mục 2) hoặc `diagram-panel--flow` (mục 4 và 4.1)
- Trong hình chỉ ghi **tên** phân hệ. Mã `Mxx` ở bảng và tiêu đề
- Mỗi phân hệ: 2–4 nhóm chức năng. Cạnh tới láng giềng khớp bảng mục 4
- Phụ thuộc một chiều. Chiều ngược là mũi tên đứt nét (sự kiện)
- Không dùng `mindmap` cho file này


Mẫu một phân hệ (nhóm chức năng minh họa; tên thật lấy từ draft):

```mermaid
flowchart LR
    EXT["Tên láng giềng"]:::ext
    subgraph SELF["Tên phân hệ"]
        subgraph G1["Đăng nhập"]
            a1["Việc"]
        end
        subgraph G2["Xác thực"]
            b1["Việc"]
        end
        subgraph G3["Phân quyền"]
            c1["Việc"]
        end
    end
    EXT -->|"hợp đồng"| SELF
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-dasharray:4 3
```


### B.4. Ngôn ngữ

Theo `locale` của job. `vi`: văn tiếng Việt, không trộn câu Anh–Việt. `en`: cùng cây mục bằng tiếng Anh. Chưa quyết định: `chưa chốt` hoặc `not decided`.

### B.5. Phần chỉ có trong draft

Writer không đưa sang bản giao: thông tin bản nháp, mâu thuẫn nguồn, bảng giả định, ma trận truy vết nội bộ, xử lý feedback.

Thứ tự và cột của các phần đó nằm ở `skills/technical-overview-orchestrator/references/pipeline/role-output-contract.md`, mục **Draft envelope (P)**. File template này không định nghĩa lại chúng.

---

## C. CSS bổ sung (dán sau CSS của `templates/document-style.md` §3)

```css
.module-block-header {
  padding: 10px 16px;
  background: linear-gradient(180deg, #f6f8fa 0%, #eef2f6 100%);
  border-left: 4px solid #57606a;
  border-radius: 0 6px 6px 0;
  font-size: 1.02rem;
  font-weight: 700;
  color: #24292f;
  margin: 1.75rem 0 0.75rem;
}
.tag-ok, .tag-review, .tag-skip {
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 1px 8px;
  border-radius: 10px;
  margin-right: 4px;
}
.tag-ok { background: #dafbe1; color: #1a7f37; border: 1px solid #4ac26b; }
.tag-review { background: #ddf4ff; color: #0550ae; border: 1px solid #54aeff; }
.tag-skip { background: #fff8c5; color: #7d4e00; border: 1px solid #d4a72c; }
.color-key { display: flex; flex-wrap: wrap; gap: 8px 14px; margin: 10px 0 0; padding: 0; list-style: none; }
.color-key li { display: inline-flex; align-items: center; gap: 6px; font-size: 0.82rem; color: #424a53; }
.color-swatch { display: inline-block; width: 14px; height: 14px; border-radius: 3px; border: 1px solid rgba(27, 31, 36, 0.15); }
.color-swatch--catalog { background: #ddf4ff; border-color: #0969da; }
.color-swatch--fulfillment { background: #dafbe1; border-color: #1a7f37; }
.color-swatch--customer { background: #fff8c5; border-color: #bf8700; }
.color-swatch--cross { background: #f6f8fa; border-color: #8c959f; }
```

---

## D. Skeleton bản giao

Thay chỗ `{{…}}` từ draft. Một `report-item` cho mỗi phân hệ. Sơ đồ lấy từ draft, bọc đúng §B.3. Bỏ dòng mục 6 trong mục lục khi không render mục 6.

    # {{PROJECT}} — Tổng quan kỹ thuật

    <style>
    /* document-style.md §3, rồi CSS §C của file này */
    </style>

    <p class="report-meta">
      <strong>Version:</strong> 0.1 &nbsp;|&nbsp;
      <strong>Status:</strong> Draft — tổng quan kỹ thuật &nbsp;|&nbsp;
      <strong>Audience:</strong> Kiến trúc sư, tech lead &nbsp;|&nbsp;
      <strong>Last updated:</strong> {{DATE}} &nbsp;|&nbsp;
      <strong>Nguồn nghiệp vụ:</strong> <a href="{{BUSINESS_OVERVIEW_HREF}}">business_overview.md</a>
    </p>

    ## Mục lục

    - [Tóm tắt điều hành](#tom-tat)
    - [1. Quy tắc nhất quán](#s1)
    - [2. Kiến trúc mục tiêu](#s2)
    - [3. Danh mục phân hệ](#s3)
    - [4. Phụ thuộc giữa các phân hệ](#s4)
      - [4.1 Cấu trúc bên trong từng phân hệ](#s41)

    ## Tóm tắt điều hành

    Bảng thống kê: số phân hệ, số khối, số cạnh phụ thuộc, dòng «Đã chốt backend / CSDL» = chưa chốt.
    Một conclusion-panel, một câu.

    ## Mục 1 — Quy tắc nhất quán giữa các tài liệu

    Bảng nguồn: tên và việc nghiệp vụ → business overview 2.2 / 3.x; mã và phụ thuộc → mục 3 và 4 file này; công nghệ → chưa chốt.

    ## Mục 2 — Kiến trúc mục tiêu

    Hình 2.1: flowchart các khối theo mục 2.1 của business overview. Không ghi framework hay cơ sở dữ liệu như quyết định đã chọn.

    ## Mục 3 — Danh mục phân hệ

    Cột: Mã, Phân hệ, Slug, Khối, Truy về business overview, Mục đích kỹ thuật.

    ## Mục 4 — Phụ thuộc giữa các phân hệ

    Bảng: Từ, Sang, Chiều (gọi hoặc sự kiện), Việc bàn giao.
    Hình 4.1 khớp bảng. Một đoạn thứ tự làm trước.

    ## Mục 4.1 — Cấu trúc bên trong từng phân hệ

    Mỗi khối một tiêu đề `module-block-header`.
    Mỗi phân hệ một `report-item`: tiêu đề `4.1.n Mxx — Tên (slug)`, hình flowchart 2–4 nhóm chức năng và láng giềng, một câu về việc phân hệ sở hữu và việc nó dùng lại từ phân hệ khác.

    ## Mục 6 — Công nghệ và prototype hiện trạng

    Chỉ khi draft có mục 6. Nhãn: Đã xác minh, Thiết kế, Chưa xác minh.

---

## E. Checklist trước khi ghi file

- [ ] Mỗi dòng mục 2.2 có một dòng mục 3 và một khối 4.1
- [ ] Không có phân hệ ngoài business overview
- [ ] Mã khớp `decisions.md`
- [ ] Bảng phụ thuộc khớp sơ đồ; không có vòng
- [ ] Mục 2 ghi chưa chốt cho backend và cơ sở dữ liệu
- [ ] Không có mục 6 khi không có repo
- [ ] Đã bỏ các mục chỉ dành cho draft
- [ ] CSS §3 document-style và §C đã dán
- [ ] `locale` đúng job
