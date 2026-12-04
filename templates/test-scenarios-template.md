# Test Scenarios Template

Khung bản **kịch bản kiểm tra một feature** sau khi `feature.md` đã chốt. Dùng cho `module-design-orchestrator`.

Một file cho một feature `in_scope`. Ba lớp: main flow, minor flow, edge case.

**Dùng bởi:** `writer-agent` khi ghi `features/<id>/test_scenarios.md`. Bản nháp là `features/<id>/test_scenarios_draft.md`, cùng các mục, chưa gắn CSS. `<id>` là thư mục tiếng Anh đã khóa (`features/auth/`).

---

## A. Khởi động

File này không tự chạy pipeline. Câu hỏi nằm ở `skills/module-design-orchestrator/references/pipeline/user-question-pack.md`, mục **Test scenarios**. Nó chạy sau khi UI preview đã khớp, đã bỏ qua, hoặc design system được để sau.

Chỉ viết khi `features/<id>/feature.md` đã có. Feature hoãn không có file.

---

## B. Quy tắc Writer

### B.1. Nguồn

| Nội dung | Nguồn | Bản này |
|----------|--------|---------|
| Việc trong nhóm, luồng, hợp đồng, cột, ranh giới tin cậy | `features/<id>/feature.md` | Đúng feature này |
| Tên feature và id | Job `scope.features` | Giữ nguyên |

`feature.md` không bị sửa. Không lấy hành vi từ feature khác. Không bịa mã lỗi, quy tắc cột, hoặc nhánh không có trong design.

### B.2. Mục bắt buộc

Tóm tắt và Mục 1–5 luôn có. Không có mã kiểm thử tự động. Không có ước lượng công việc.

### B.3. Ba lớp

| Lớp | Mã | Lấy từ `feature.md` | Mỗi kịch bản kiểm tra |
|-----|-----|---------------------|------------------------|
| Main flow | `<ID>-MF-nn` | Mục 2, đường tới kết quả thành công | Đúng vai, đủ bước, đầu ra khớp mục 3, dữ liệu mục 4 được ghi đúng |
| Minor flow | `<ID>-MN-nn` | Nhánh còn lại trên hình mục 2, đoạn lỗi thường gặp, sự kiện mục 3 | Từ chối hoặc phát sự kiện đúng lúc. Không ghi dữ liệu của đường chính |
| Edge case | `<ID>-EC-nn` | Biên ở mục 3 và mục 4: trống, sai kiểu, trùng khóa, khóa ngoại không có. Mục 6 khi có ranh giới tin cậy | Một biên một kịch bản |

`<ID>` là feature id viết hoa (`auth` → `AUTH`, `access-token` → `ACCESS-TOKEN`). `nn` là 01, 02, … trong từng lớp.

Mỗi node ở bảng việc mục 1 có ít nhất một kịch bản trỏ tới nó. Trong từng lớp, thứ tự thẻ đi theo thứ tự phụ thuộc của mục 1. Mục 3 của file test case có một câu khi design không có nhánh phụ và không có sự kiện. Không tạo kịch bản cho nhánh đó.

### B.4. Một thẻ

Mỗi kịch bản một `report-item` và một kết quả quan sát được. Tiêu đề là kết quả đó trong một câu. Một operation trong design là một thẻ: create, update, và delete là ba thẻ khi design ghi ba operation. Thẻ lọc danh sách chỉ có khi `feature.md` đã nêu field lọc và tập kết quả. Chưa nêu thì ghi vào Mục 5, không bịa tập kết quả. Các trường: lớp, neo (mục và node hoặc dòng trong `feature.md`), vai, điều kiện trước, bước, kết quả đúng, dữ liệu tối thiểu.

Kết quả đúng chỉ ghi điều `feature.md` đã viết. Chỗ chưa đủ để chốt kết quả thì không điền kết quả bịa. Thêm một dòng ở Mục 5.

### B.5. Ngôn ngữ

Văn xuôi theo `locale` của job. `vi`: văn tiếng Việt. `en`: cùng cây mục bằng tiếng Anh. Tên lớp trong bảng và trong thẻ giữ tiếng Anh: `Main flow`, `Minor flow`, `Edge case`.

### B.6. Phần chỉ có trong draft

Bản nháp mở bằng tiêu đề bản nháp và bảng Draft info. Cột: Project, Locale, Module, Feature, đường dẫn `feature.md`. Writer không đưa hai phần đó sang bản giao. Bản nháp không có CSS.

---

## C. CSS

Không có CSS riêng. Bản giao dán `templates/document-style.md` §3. Bản nháp không dán.

---

## D. Skeleton bản giao

    # {{MXX}} — {{FEATURE}} — Test scenarios

    <style>
    /* document-style.md §3 */
    </style>

    <p class="report-meta">
      <strong>Version:</strong> 0.1 &nbsp;|&nbsp;
      <strong>Status:</strong> Draft — test scenarios &nbsp;|&nbsp;
      <strong>Audience:</strong> QA, người implement &nbsp;|&nbsp;
      <strong>Last updated:</strong> {{DATE}} &nbsp;|&nbsp;
      <strong>Phân hệ:</strong> {{MXX}} <code>{{SLUG}}</code> &nbsp;|&nbsp;
      <strong>Feature:</strong> <code>{{FEATURE_ID}}</code> &nbsp;|&nbsp;
      <strong>Nguồn:</strong> <code>features/{{FEATURE_ID}}/feature.md</code>
    </p>

    ## Mục lục

    - [Tóm tắt](#tom-tat)
    - [1. Truy vết](#s1)
    - [2. Main flow](#s2)
    - [3. Minor flow](#s3)
    - [4. Edge case](#s4)
    - [5. Câu hỏi mở](#s5)

    ## Tóm tắt

    Một conclusion-panel: số kịch bản main, minor, edge. Một câu: bộ này kiểm tra nhóm 4.1 nào.

    ## Mục 1 — Truy vết

    | Neo trong feature.md | Lớp | Mã |
    |----------------------|-----|-----|
    | Mục 2, node {{NODE}} | Main flow | {{ID}}-MF-01 |
    | Mục 2, nhánh {{BRANCH}} | Minor flow | {{ID}}-MN-01 |
    | Mục 4, cột {{COLUMN}} | Edge case | {{ID}}-EC-01 |

    ## Mục 2 — Main flow

    <div class="report-item">
    <h2 class="report-item-title"><span class="item-badge">{{ID}}-MF-01</span> {{TITLE — một câu kết quả}}</h2>

    | | |
    |---|---|
    | Lớp | Main flow |
    | Neo | feature.md mục 2, node {{NODE}}; mục 3, thao tác {{OP}} |
    | Vai | {{ACTOR}} |
    | Điều kiện trước | {{PRECONDITION}} |

    **Bước**

    1. {{STEP}}

    **Kết quả đúng**

    {{RESULT từ feature.md}}

    **Dữ liệu tối thiểu**

    {{DATA}}

    </div>

    ## Mục 3 — Minor flow

    Cùng thẻ, mã `{{ID}}-MN-nn`. Khi design không có nhánh phụ và không phát sự kiện: một câu, không có thẻ.

    ## Mục 4 — Edge case

    Cùng thẻ, mã `{{ID}}-EC-nn`. Một biên một thẻ. Mục 6 chỉ khi feature.md có ranh giới tin cậy: sai vai, chưa đăng nhập, hết phiên — đúng điều mục 6 đã viết.

    ## Mục 5 — Câu hỏi mở

    | Mã | Neo | Thiếu gì để chốt kết quả đúng |
    |----|-----|-------------------------------|
    | — | — | Không có |

    Khi có chỗ thiếu, điền mã kịch bản liên quan, mục trong feature.md, và điều design chưa ghi. Không bịa giá trị thay cho dòng này.

---

## E. Checklist trước khi ghi file

- [ ] `features/<id>/feature.md` đã có và feature là `in_scope`
- [ ] File nháp là `test_scenarios_draft.md`. Bản giao là `test_scenarios.md`
- [ ] Mục 1 trỏ tới từng node ở bảng việc của feature.md
- [ ] Main flow bám đường thành công ở mục 2
- [ ] Minor flow chỉ gồm nhánh, lỗi thường gặp, hoặc sự kiện đã có trong feature.md
- [ ] Edge case là một biên của mục 3 hoặc mục 4, hoặc điều mục 6 đã viết
- [ ] Mỗi thẻ là một kết quả, một operation. Không gộp create, update, delete
- [ ] Thẻ lọc chỉ khi design đã nêu field lọc và tập kết quả
- [ ] Trong từng lớp, thứ tự thẻ theo thứ tự phụ thuộc mục 1
- [ ] Kết quả đúng không thêm mã lỗi hoặc quy tắc mới
- [ ] Chỗ design chưa đủ nằm ở Mục 5
- [ ] Bản giao đã dán CSS §3. Bản nháp không có CSS và không còn bảng Draft info
- [ ] `locale` đúng job cho văn xuôi
