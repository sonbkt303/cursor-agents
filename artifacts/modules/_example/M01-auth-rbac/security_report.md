# Security — M01 Người dùng và Phân quyền

**Mode:** Advise
**Domain:** App
**Verdict:** PASS_WITH_NOTES

Chỉ xét feature đang làm và đụng danh tính hoặc quyền: `auth`, `permission`.

| Mức | Finding | Kiểm soát trong thiết kế |
|-----|---------|--------------------------|
| Medium | Refresh token bị lấy cắp còn dùng được đến lần xoay | AUTH-rotate: dùng một lần, lần sau bị từ chối |
| Low | Cache quyền 60 giây còn hiệu lực sau khi gỡ vai trò | PERM-cache ghi rõ cửa sổ. Thu hồi phiên xóa cache theo `sub` |

Không có finding Critical hoặc High thiếu kiểm soát. Không sửa draft trong báo cáo này.
