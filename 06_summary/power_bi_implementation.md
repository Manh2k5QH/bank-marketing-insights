# Đặc tả triển khai Power BI Desktop

## 1. Import và kiểu dữ liệu

Dùng Import mode. Tạo parameter thư mục nguồn trong Power Query để di chuyển PBIX. Chọn UTF-8 và dấu phẩy cho các tệp xuất. Đổi tên `02_data_analysis/artifacts/fact_campaign.csv` thành **FactCampaign**. Whole Number cho row_id, age, balance, day, duration, campaign, pdays, previous, conversion_flag. Các cột còn lại kiểu Text, kể cả campaign_bin. Grain là một bản ghi UCI. Giữ row_id để kiểm tra tính duy nhất trong snapshot.

Import `03_model_and_value/artifacts/model_comparison.csv` thành **ModelBenchmark**. Grain là một cặp model × top_k. selected_records là Whole Number. Các chỉ số còn lại là Decimal Number, dùng locale en-US khi chuyển kiểu. Giữ bảng độc lập. Tắt Auto date/time. Không tạo date giả từ day/month.

## 2. Dimensions và relationship

Tạo ba bảng bằng New Table. Đặt `MonthCode` sort by `MonthNo`, `Band` sort by `BandOrder`. Dùng cột dimension cho slicer và trục. Ẩn khóa kỹ thuật và cột gốc tương ứng trong fact khỏi report view.

```dax
DimMonth =
DATATABLE("MonthCode", STRING, "MonthNo", INTEGER,
    {{"jan",1},{"feb",2},{"mar",3},{"apr",4},{"may",5},{"jun",6},
     {"jul",7},{"aug",8},{"sep",9},{"oct",10},{"nov",11},{"dec",12}})

DimAttempt =
DATATABLE("Band", STRING, "BandOrder", INTEGER,
    {{"1",1},{"2",2},{"3",3},{"4-5",4},{"6+",5}})

DimOutcome =
DISTINCT(SELECTCOLUMNS(FactCampaign, "Outcome", FactCampaign[poutcome]))
```

| Phía 1 | Phía nhiều | Active | Filter |
|---|---|---|---|
| DimMonth[MonthCode] | FactCampaign[month] | Có | Single |
| DimOutcome[Outcome] | FactCampaign[poutcome] | Có | Single |
| DimAttempt[Band] | FactCampaign[campaign_bin] | Có | Single |

`DimOutcome` mô tả kết quả chiến dịch trước. `FactCampaign[y]` là kết quả của bản ghi hiện tại. Không nối aggregate với fact. [Hướng dẫn star schema của Microsoft](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)

## 3. Measures cho trang lịch sử

Tạo từng measure riêng. Format Rate và Share thành phần trăm, số đếm là số nguyên. Giữ BLANK khi mẫu số bằng 0. Tắt self-filter trên visual kết quả nếu người xem cần giữ mốc tổng thể. Mốc baseline toàn nguồn chủ động bỏ mọi slicer.

```dax
Records = COUNTROWS(FactCampaign)
Subscriptions = SUM(FactCampaign[conversion_flag])
Subscription Rate = DIVIDE([Subscriptions], [Records])
Portfolio Rate = CALCULATE([Subscription Rate], REMOVEFILTERS(FactCampaign), REMOVEFILTERS(DimMonth), REMOVEFILTERS(DimOutcome), REMOVEFILTERS(DimAttempt))
Recorded Attempts = SUM(FactCampaign[campaign])
Recorded Attempts per Subscription = DIVIDE([Recorded Attempts], [Subscriptions])
Unknown Channel Records = CALCULATE([Records], KEEPFILTERS(FactCampaign[contact] = "unknown"))
Unknown Channel Share = DIVIDE([Unknown Channel Records], [Records])
```

Recorded Attempts cộng trường campaign trên bản ghi nguồn. Công cụ này đo khối lượng ghi nhận, chưa đối soát được với nhật ký cuộc gọi.

## 4. Measures cho benchmark

Dùng model làm legend hoặc slicer một lựa chọn và top_k làm trục phần trăm. Các KPI card cần cả model và top_k. Giữ total trống khi có nhiều cặp. Định dạng Precision, Capture và Holdout Rate theo %, Lift theo `0.00"x"`.

```dax
Benchmark Precision = IF(COUNTROWS(ModelBenchmark) = 1, SELECTEDVALUE(ModelBenchmark[precision]))
Benchmark Capture = IF(COUNTROWS(ModelBenchmark) = 1, SELECTEDVALUE(ModelBenchmark[capture]))
Benchmark Holdout Rate = IF(COUNTROWS(ModelBenchmark) = 1, SELECTEDVALUE(ModelBenchmark[holdout_rate]))
Benchmark Lift = DIVIDE([Benchmark Precision], [Benchmark Holdout Rate])
Benchmark Selected = IF(COUNTROWS(ModelBenchmark) = 1, SELECTEDVALUE(ModelBenchmark[selected_records]))
```

Giữ tương tác giữa slicer lịch sử và benchmark tắt. Cả hai có ngữ cảnh mẫu khác nhau.

## 5. Bố cục ba trang

1. **Kết quả chiến dịch**. Cards Records, Subscriptions, Subscription Rate. Bar phân bố `y` theo Records. Bar tỷ lệ theo prior outcome và attempt band, tooltip Records và Subscriptions. Đường tham chiếu Portfolio Rate. Nếu dùng biểu đồ theo tháng, ghi “Tháng trong năm, gộp các năm”.
2. **Ưu tiên và năng lực**. Hai line chart cùng trục top_k cho lift và capture, thêm baseline lift = 1. Bảng model × top_k có selected, precision, capture, lift. Giải thích holdout là 13.564 dòng và top 30% là công suất thử nghiệm.
3. **Chất lượng và sẵn sàng pilot**. Cards Unknown Channel Share và số dòng. Matrix theo contact và prior outcome kiểm tra mẫu nhỏ. Hiển thị nguồn, grain và trạng thái từng điều kiện pilot. Các KPI CRM để “Chưa có dữ liệu” đến khi có nguồn.

## 6. Mở rộng sau khi có CRM

Tạo FactAssignment ở grain một khách hàng × campaign × lần phân bổ, có AssignmentID, Arm, AssignedDate, ConvertedWithinWindow. FactAttempt ở grain một AttemptID, lưu AssignmentID, attempted_at, connected, opt_out, complaint, cost. DimDate lọc ngày phân bổ cho ITT. Dùng role-playing date hoặc mô hình riêng cho ngày gọi. Chốt cửa sổ đo, đối soát khóa và quy tắc attribution trước khi nối. Ưu tiên báo cáo theo ngày phân bổ và giữ khách không được gọi trong mẫu số ITT.

```dax
Pilot Assigned = COUNTROWS(FactAssignment)
Pilot Conversions = SUM(FactAssignment[ConvertedWithinWindow])
Pilot ITT Rate = DIVIDE([Pilot Conversions], [Pilot Assigned])
Pilot ITT Delta =
VAR Treatment = CALCULATE([Pilot ITT Rate], FactAssignment[Arm] = "Treatment")
VAR ControlRate = CALCULATE([Pilot ITT Rate], FactAssignment[Arm] = "Control")
RETURN IF(NOT ISBLANK(Treatment) && NOT ISBLANK(ControlRate), Treatment - ControlRate)
```

Dùng cờ 0/1 với cohort đã đủ cửa sổ theo dõi. Công bố khoảng tin cậy cùng delta. Tính lãi tăng thêm theo chênh lệch giá trị chuyển đổi và tổng chi phí giữa hai arm đã chuẩn hóa theo quy mô. Finance duyệt đơn giá và giá trị biên. Complaint, opt-out và cap violations cần định nghĩa mẫu số và ngưỡng được duyệt.

## 7. UAT trước bàn giao

- Tổng 45.211 dòng, 5.289 đăng ký, 11,69848%. Khóa row_id có 45.211 giá trị khác nhau.
- DimOutcome = success cho 1.511 dòng và 978 đăng ký. Các nhóm cộng đúng tổng. Unknown channel = 13.020.
- Logistic Regression @ 30% cho 4.069 dòng, 45,66% precision, 53,87% capture và 1,80× lift. Chọn nhiều top_k làm card trống.
- Tháng hiển thị đúng thứ tự. Chọn tháng, outcome hoặc band chỉ lọc trang lịch sử. Mốc Portfolio Rate giữ nguyên.
- Đối soát khi refresh, ghi snapshot và owner. Kiểm tra quyền truy cập trước khi chia sẻ. Xuất ảnh và cập nhật README sau khi UAT Power BI Desktop.

