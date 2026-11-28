# Rà soát portfolio và quyết định BA

| Ưu tiên | Vấn đề | Xử lý và tiêu chí kiểm |
|---|---|---|
| P0 | Funnel dùng channel đã biết như bước kết nối, dù y=yes có thể nằm trong unknown | Biểu đồ outcome phân hoạch thành yes/no, tổng bằng số bản ghi |
| P0 | Mô hình dùng dữ liệu lần liên hệ cuối để xếp hạng trước cuộc gọi | Loại duration, campaign, contact, day, month khỏi cả Python và SQL. CRM cần xác minh snapshot tại scoring time |
| P0 | Kịch bản giá trị dùng baseline toàn mẫu cho holdout | So cohort cùng holdout và cùng số slot. Tách chi phí, tác động pilot và benchmark |
| P1 | Grain, eligibility và mẫu số lẫn giữa UCI và CRM | Dùng record rate cho UCI, ITT theo assignment cho pilot |
| P1 | Thiếu cấu hình Power BI, quan hệ và đối soát | Handoff có bảng, cardinality, DAX, tương tác trang và UAT |
| P1 | Bằng chứng báo cáo chưa nối đến story và ca kiểm thử | US-13/14 → FR-13/14 → TC-16/17. Tách nghiệm thu portfolio và pilot |
| P2 | Chưa có audit timestamp, actual calls, nhóm demography được phép và unit economics | Các đầu vào mở cần owner phê duyệt trước pilot |

State của CRM, SLA, quyền truy cập, guardrail và ký duyệt UAT là yêu cầu đề xuất. Quy trình AS-IS mô tả giả định cần xác nhận với stakeholder. Power BI được đặc tả cho đợt triển khai tiếp theo.


## Bằng chứng đối soát

Đã chạy hai pipeline Python và ba script DuckDB. Đã kiểm tra bốn QA check, nhãn ngoài miền, số dòng và số đăng ký, mẫu số phân khúc, độ khớp giữa hai đầu ra Logistic Regression, ba biểu đồ, XML ba trang sơ đồ và liên kết nội bộ. Report đã dựng trong Power BI Desktop và lưu PBIX. Đã kiểm tra hiển thị ba trang, KPI tham chiếu và dữ liệu import. UAT nghiệp vụ và UAT CRM cần stakeholder nghiệm thu.
