---
name: fin-unit-economics-cac-ltv
description: >-
  Kích hoạt khi: Doanh nghiệp TMĐT, bán lẻ, D2C hoặc SaaS muốn biết mỗi đơn hàng hoặc mỗi khách hàng mới thực sự mang lại lãi hay lỗ sau chi phí marketing và vận hành. Đo lường và tối ưu hiệu quả kinh tế trên từng đơn vị khách hàng hoặc đơn hàng (Unit Economics) thông qua CAC, LTV, Biên đóng góp (Contribution Margin) và Thời gian hoàn vốn CAC Payback Period. Đầu ra: Bảng tính Unit Economics chi tiết theo kênh bán hàng và theo nhóm khách hàng (Cohort).
---

# Phân tích Unit Economics (CAC, LTV, Contribution Margin, Payback)

> **Nhóm chuyên môn:** Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn | **Repository:** `vbc-official/fin-unit-economics-cac-ltv`

## 1. Khi nào kích hoạt
- Doanh nghiệp TMĐT, bán lẻ, D2C hoặc SaaS muốn biết mỗi đơn hàng hoặc mỗi khách hàng mới thực sự mang lại lãi hay lỗ sau chi phí marketing và vận hành.
- Cần quyết định có nên tăng ngân sách quảng cáo mở rộng quy mô (Scale-up) hay phải tối ưu lại tỷ lệ giữ chân và giá vốn trước.
- Chuẩn bị số liệu Unit Economics thuyết phục nhà đầu tư trong vòng gọi vốn Seed hoặc Series A/B.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Chuẩn mực phân tích tài chính mô hình kinh doanh số (SaaS, E-commerce, Marketplace) của hệ sinh thái đầu tư mạo hiểm.
- Nguyên tắc kế toán quản trị phân loại Chi phí biến đổi (Variable Costs) và Chi phí cố định (Fixed Costs).
- Quy tắc đối chiếu doanh thu thuần sau hoàn hủy, chiết khấu và thuế gián thu (VAT) để tránh thổi phồng LTV.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Chi phí thu hút khách hàng (S&M)** | Tổng chi phí quảng cáo, hoa hồng bán hàng, lương đội ngũ sales/marketing, khuyến mãi khách mới trong kỳ. |
| **Số lượng khách hàng mới** | Số khách hàng thực sự phát sinh giao dịch trả tiền lần đầu trong cùng kỳ tính chi phí. |
| **Giá trị đơn hàng & Tần suất mua** | AOV (Average Order Value), số lần mua lặp lại trung bình hoặc vòng đời khách hàng (Lifespan / Churn Rate). |
| **Biên lợi nhuận gộp & Biến phí** | Giá vốn hàng bán, phí sàn/thanh toán, phí vận chuyển, đóng gói, tỷ lệ hoàn hàng. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Chuẩn hóa phạm vi đơn vị phân tích và kỳ dữ liệu
  - Xác định đơn vị đo lường phù hợp: theo từng Khách hàng (Customer-level) cho mô hình lặp lại/SaaS, hoặc theo từng Đơn hàng (Order-level) cho bán lẻ.
  - Đồng bộ kỳ ghi nhận chi phí S&M và số khách hàng mới, có xét độ trễ chu kỳ bán hàng (Sales Cycle Lag) nếu là B2B.

### Bước 2: Tính Chi phí thu hút khách hàng (Blended CAC & Paid CAC)
  - Tính Paid CAC (chỉ gồm chi phí quảng cáo trả phí / khách từ kênh trả phí) và Fully-loaded CAC (gồm cả lương đội ngũ S&M, công cụ, agency).
  - Phân tách CAC theo từng kênh (Facebook, Google, TikTok, Sales trực tiếp) để phát hiện kênh đang đốt tiền.

### Bước 3: Tính Biên đóng góp (Contribution Margin) ở 3 cấp độ
  - CM1: Doanh thu thuần trừ Giá vốn hàng bán (Gross Profit).
  - CM2: CM1 trừ chi phí biến đổi thực hiện đơn hàng (vận chuyển, đóng gói, phí cổng thanh toán, hoàn hủy).
  - CM3: CM2 trừ chi phí marketing biến đổi để tạo ra đơn hàng đó.

### Bước 4: Tính Giá trị vòng đời khách hàng (LTV) và Thời gian hoàn vốn (Payback)
  - Tính LTV dựa trên Biên lợi nhuận gộp hoặc CM2 (TUYỆT ĐỐI không tính trên Doanh thu gộp) nhân với vòng đời khách hàng thực tế.
  - Tính tỷ lệ LTV/CAC và số tháng cần thiết để thu hồi lại chi phí CAC ban đầu (CAC Payback Period).

### Bước 5: Phân tích độ nhạy và đề xuất ngưỡng ra quyết định
  - Chạy phân tích nhóm khách hàng (Cohort) theo tháng gia nhập để kiểm tra xu hướng LTV có bị suy giảm khi scale hay không.
  - Đề xuất các đòn bẩy cải thiện: tăng AOV qua bán chéo, giảm tỷ lệ rời bỏ (Churn), hoặc cắt giảm kênh có Payback vượt ngưỡng.

## 5. Công thức & Quy tắc kiểm soát
- Fully-loaded CAC = (Tổng chi phí Sales + Marketing trong kỳ) / (Số khách hàng mới trả tiền trong kỳ).
- LTV (mô hình định kỳ) = (ARPU x Biên lợi nhuận gộp %) / Tỷ lệ rời bỏ hàng tháng (Monthly Churn Rate).
- LTV (mô hình bán lẻ) = AOV x Tần suất mua/năm x Số năm gắn bó x Biên đóng góp CM2 (%).
- CAC Payback (tháng) = CAC / (Doanh thu bình quân tháng x Biên lợi nhuận gộp %).
- Ngưỡng chuẩn lành mạnh: LTV / CAC >= 3.0x và CAC Payback <= 12 tháng (hoặc ngay trên đơn đầu tiên với D2C vốn mỏng).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Tính LTV bằng Doanh thu thay vì Lợi nhuận gộp/Biên đóng góp, dẫn đến ảo tưởng tỷ lệ LTV/CAC rất cao dù đang lỗ.
- [!] Chỉ lấy chi phí chạy Ads chia cho tổng khách hàng (kể cả khách tự nhiên/giới thiệu) làm CAC bị làm đẹp giả tạo.
- [!] Quên trừ tỷ lệ hoàn hàng, mã giảm giá và phí sàn TMĐT khiến CM2 thực tế thấp hơn nhiều so với tính toán trên giấy.

### Checklist đầu ra bắt buộc
- [ ] Bảng tính Unit Economics chi tiết theo kênh bán hàng và theo nhóm khách hàng (Cohort).
- [ ] Thác nước Biên đóng góp (Contribution Margin Waterfall) từ Doanh thu gộp đến CM1, CM2, CM3.
- [ ] Bảng so sánh các chỉ số thực tế (CAC, LTV, LTV/CAC, Payback) với chuẩn ngành.
- [ ] Danh sách khuyến nghị tối ưu kênh marketing và chính sách giá/khuyến mãi.
