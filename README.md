# Bank Telemarketing Optimization

## 1. Câu hỏi kinh doanh

Với năng lực gọi có hạn, đội Telesales nên ưu tiên hồ sơ nào để cải thiện kết quả mở tiền gửi kỳ hạn? Sales Director dùng phân tích để quyết định có nên thử nghiệm hàng đợi ưu tiên. Compliance dùng bộ yêu cầu để kiểm soát điều kiện liên hệ và tiêu chí dừng.

## 2. Nguồn dữ liệu

Một tệp [UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing), phiên bản `bank-full.csv`, gồm **45.211 bản ghi, 16 biến đầu vào và nhãn y**. UCI mô tả tệp theo thứ tự ngày. Tệp có tháng và ngày trong tháng của lần liên hệ gần nhất, nên không xác định được năm hoặc khoảng thời gian chính xác từ bản trích xuất. UCI công bố bộ dữ liệu theo CC BY 4.0.

## 3. Xử lý và phương pháp

- Đối soát tổng dòng và kết quả đăng ký bằng DuckDB và CSV. Giữ `unknown` như một giá trị được ghi nhận. Một dòng là một bản ghi nguồn. `row_id` là chỉ mục trong snapshot.
- Phân tích tỷ lệ cùng cỡ mẫu theo kết quả chiến dịch trước và số lượt liên hệ ghi nhận, dùng toàn bộ 45.211 dòng.
- Đánh giá Logistic Regression và Gradient Boosting trên 30% dòng cuối, huấn luyện trên 70% đầu. Bỏ `duration`, `campaign`, `contact`, `day`, `month` khỏi predictors vì dữ liệu ghi nhận trạng thái của lần liên hệ cuối. Các trường còn lại cần hợp đồng snapshot trước khi triển khai CRM.

## 4. Kết quả chính

1. **5.289/45.211 (11,70%)** bản ghi có đăng ký. Đây là mốc toàn mẫu cho các biểu đồ mô tả.
2. Nhóm từng có kết quả `success` đạt **64,73% (978/1.511)** so với **9,16% (3.386/36.959)** ở nhóm `unknown`. Đây là tín hiệu để kiểm tra chất lượng lịch sử CRM.
3. Nhóm ghi nhận một lượt liên hệ đạt **14,60%** trên 17.544 dòng, còn nhóm 6+ đạt **5,81%** trên 4.355 dòng. Khác biệt có thể do cách chọn hồ sơ để gọi lại.
4. Logistic Regression trên holdout chọn **4.069/13.564** dòng ở top 30%, đạt **45,66% precision**, **53,87% capture**, **1,80× lift** so với tỷ lệ holdout **25,43%**.

![Tỷ lệ đăng ký theo phân khúc](02_data_analysis/artifacts/conversion_by_segment.png)

[Phân bố kết quả](02_data_analysis/artifacts/campaign_outcomes.png) · [Lift và capture theo công suất](02_data_analysis/artifacts/topk_lift_capture.png) · [Đặc tả Power BI](06_summary/power_bi_implementation.md). Hai biểu đồ phân tích và biểu đồ benchmark là bản xem trước. [Mở report Power BI (.pbix)](05_power_bi/Bank_Marketing_Insights.pbix) · [Hướng dẫn report và model](05_power_bi/README.md).

## 5. Đề xuất hành động

Telesales và Analytics nên thử nghiệm ngẫu nhiên BAU và xếp hạng, phân bổ năng lực gọi tương đương và chọn công suất theo staffing. Compliance phải duyệt consent, suppression, contact cap và tiêu chí dừng trước khi chạy. Sales xem xét mở rộng dựa trên chênh lệch tỷ lệ đăng ký theo nhóm được phân bổ và kết quả guardrail.

## 6. Hạn chế

Thiếu mã khách hàng, lịch sử sự kiện gọi, trạng thái đủ điều kiện, nhóm đối chứng, chi phí và giá trị tiền gửi. Dữ liệu không cho phép đếm khách hàng duy nhất, đo tỷ lệ kết nối, dựng chuỗi thời gian đầy đủ hay kết luận ROI. Hiệu quả offline là khả năng xếp hạng trên mẫu holdout lịch sử.

## Hồ sơ bàn giao

- [Bối cảnh và stakeholder](01_context_and_stakeholders/context_and_process.md) · [BRD](04_requirements/BRD.md) · [User stories](04_requirements/user_stories.md) · [RTM](04_requirements/RTM.md) · [UAT](04_requirements/RTM_test_cases_and_UAT.md)
- [Sơ đồ AS-IS/TO-BE](04_requirements/process_diagrams/bank_telemarketing_process.drawio) · [Luồng BA, ERD và pilot](04_requirements/process_diagrams/analysis_delivery.drawio)
- [KPI](02_data_analysis/data_analysis_and_kpi.md) · [DuckDB](02_data_analysis/sql/README.md) · [Mô hình và pilot](03_model_and_value/model_and_value.md) · [Nhật ký rà soát](06_summary/portfolio_review.md)

## Chạy lại

Từ thư mục dự án với Python và các phiên bản trong `requirements.txt`.

```shell
python -m pip install -r requirements.txt
python scripts/build_portfolio.py --input data/bank-full.csv --output 02_data_analysis/artifacts
python 03_model_and_value/run_models.py --input data/bank-full.csv --output 03_model_and_value/artifacts
```

