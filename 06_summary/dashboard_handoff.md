# Bàn giao báo cáo Power BI

[Report PBIX](../05_power_bi/Bank_Marketing_Insights.pbix) đã được tạo bằng Power BI Desktop, nạp dữ liệu và kiểm tra hiển thị ba trang.

[PBIP nguồn](../05_power_bi/Bank_Marketing_Insights.pbip) · [DAX thực tế](../05_power_bi/sage_measures.dax) · [Hướng dẫn report](../05_power_bi/README.md).

Model import có 5 bảng, 3 relationship một chiều và 27 measures. Đối soát tại Desktop 45.211 hồ sơ trong bảng, 5.289 đăng ký và tỷ lệ 11,70%. Trang benchmark mặc định Logistic Regression / top 30% đạt 4.069 hồ sơ, precision 45,66% và lift 1,80×. Trang chất lượng hiển thị unknown channel 28,80% và unknown education 4,11%.

PBIX được lưu cục bộ. Refresh trên máy khác cần cập nhật đường dẫn File.Contents. UAT nghiệp vụ và pilot CRM cần stakeholder thực hiện theo bộ tiêu chí đã bàn giao.
