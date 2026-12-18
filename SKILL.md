---
name: fnb-seasonal-promo-combo-design
description: >-
  Kích hoạt khi: Quán ăn, nhà hàng hoặc quán cafe bị vắng khách vào các khung giờ thấp điểm trong ngày (ví dụ 14h00-17h00) hoặc các ngày đầu tuần (Thứ 2 - Thứ 4). Xây dựng chiến lược khuyến mãi thông minh trong ngành F&B: thiết kế các gói Combo theo mùa/dịp lễ (Tết, Mùa hè, Giáng sinh) và chương trình kích cầu giờ thấp điểm (Happy Hour, Afternoon Tea) giúp tăng doanh thu và tận dụng công suất dư thừa mà không phá vỡ định vị giá. Đầu ra: Bảng tính thiết kế Combo theo mùa & Giờ thấp điểm (tính sẵn Food Cost % và Lãi gộp bằng tiền).
---

# Thiết kế Combo theo mùa và chương trình khuyến mãi tăng khách giờ thấp điểm

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Repository:** `vbc-official/fnb-seasonal-promo-combo-design`

## 1. Khi nào kích hoạt
- Quán ăn, nhà hàng hoặc quán cafe bị vắng khách vào các khung giờ thấp điểm trong ngày (ví dụ 14h00-17h00) hoặc các ngày đầu tuần (Thứ 2 - Thứ 4).
- Chuẩn bị tung ra bộ sưu tập món mới theo mùa (Seasonal Menu) hoặc gói Combo cho dịp lễ hội (Valentine, 8/3, Trung thu, Noel, Tết).
- Muốn kích cầu doanh số nhưng không muốn dùng chiêu 'Giảm giá 50% toàn menu' gây mất giá trị thương hiệu và thu hút tệp khách chỉ săn giảm giá.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Thương mại 2005 và Nghị định 81/2018/NĐ-CP (sửa đổi bởi Nghị định 128/2024/NĐ-CP) về hoạt động xúc tiến thương mại (hạn mức khuyến mãi, thủ tục thông báo/đăng ký khuyến mãi với Sở Công Thương nếu thuộc diện).
- Nguyên lý Quản trị Doanh thu Nhà hàng (Restaurant Revenue Management - RevPASH: Revenue Per Available Seat Hour).
- Tâm lý học hành vi định giá (Bundling, Anchoring, Decoy Effect) trong thiết kế Combo F&B.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Khung giờ/ngày thấp điểm cần kéo khách** | Khung giờ vắng khách cụ thể (ví dụ 14h-17h) và tệp khách hàng tiềm năng quanh khu vực vào giờ đó (nhân viên văn phòng, sinh viên, mẹ bỉm sữa). |
| **Danh sách món & biên lợi nhuận** | Giá vốn và lãi gộp của các món định đưa vào Combo (nên kết hợp món chính hút khách + món phụ/đồ uống có biên lãi cao). |
| **Mùa vụ hoặc dịp lễ mục tiêu** | Sự kiện/mùa cụ thể (Mùa xoài/vải, Mùa mưa, Mùa lễ hội cuối năm) và thời gian chạy chương trình. |
| **Ngân sách & mục tiêu doanh thu** | Mức Food Cost tối đa cho phép của Combo (thường <= 32-35%) và số lượng Combo kỳ vọng bán được. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Xác định mục tiêu khuyến mãi và đối tượng khách hàng theo khung giờ
  - Đo lường chỉ số RevPASH (Doanh thu trên mỗi ghế khả dụng theo giờ) để khoanh vùng chính xác khung giờ cần kích cầu (chỉ khuyến mãi đúng khung giờ thấp điểm, không áp dụng tràn lan sang giờ cao điểm đang kín bàn).
  - Xác định đúng tệp khách xuất hiện vào giờ đó (ví dụ: 14h-17h là dân văn phòng họp nhóm cần Set Trà chiều, hoặc sinh viên cần Combo đồng giá nhẹ nhàng).

### Bước 2: Thiết kế cấu trúc Combo tối ưu Lãi gộp bằng tiền (Bundle Engineering)
  - Ghép cặp thông minh: 1 món chủ lực có độ nhận diện cao (nhưng Food Cost trung bình) + 1 đồ uống hoặc món ăn kèm có Food Cost rất thấp (15-20%) để kéo biên lợi nhuận chung của cả Combo lên mức an toàn.
  - Áp dụng hiệu ứng mồi nhử (Decoy Effect) với 3 lựa chọn: Combo 1 người, Combo 2 người và Combo Nhóm 4 người có mức tiết kiệm tăng dần để hướng khách chọn gói lớn hơn.

### Bước 3: Lựa chọn hình thức khuyến mãi bảo vệ thương hiệu thay vì giảm giá trực tiếp
  - Ưu tiên các hình thức giữ nguyên giá trị cảm nhận: Tặng kèm món phụ (Free Dessert/Drink), Mua 1 Tặng 1 cho nhóm đồ uống lãi cao vào Happy Hour, hoặc Nâng cấp size miễn phí.
  - Gắn điều kiện giới hạn rõ ràng (Time-boxed & Scarcity): chỉ áp dụng từ 14h-17h Thứ 2 đến Thứ 5, hoặc chỉ bán 30 phần mỗi ngày với món theo mùa.

### Bước 4: Kiểm tra tuân thủ pháp luật về Khuyến mãi (Nghị định 81/2018 & 128/2024)
  - Đảm bảo mức giảm giá không vượt quá hạn mức tối đa 50% (trừ các chương trình khuyến mãi tập trung theo quy định nhà nước).
  - Kiểm tra xem chương trình có thuộc diện phải thông báo hoạt động khuyến mãi trực tuyến đến Sở Công Thương trước khi thực hiện hay được miễn thông báo (như khuyến mãi có tổng giá trị giải thưởng dưới 100 triệu đồng hoặc bán hàng qua sàn TMĐT tùy trường hợp theo Nghị định 128/2024/NĐ-CP).

### Bước 5: Truyền thông tại điểm bán và đo lường hiệu quả sau chiến dịch
  - Đặt Tent-card tại bàn, Standee ngoài cửa và chạy bài quảng cáo bán kính 2-3km quanh quán nhắm vào khung giờ trước giờ thấp điểm 1-2 tiếng.
  - Đánh giá hiệu quả sau 14-30 ngày dựa trên Lãi gộp tăng thêm (Incremental Profit) và Tỷ lệ khách quay lại vào giờ bình thường.

## 5. Công thức & Quy tắc kiểm soát
- RevPASH (Doanh thu trên mỗi ghế mỗi giờ) = Tổng doanh thu trong khung giờ / (Số lượng ghế x Số giờ hoạt động).
- Food Cost % của Combo = (Tổng giá vốn tất cả các món trong Combo / Giá bán Combo chưa VAT) x 100%.
- Quy tắc hòa vốn khuyến mãi: Nếu giảm giá 20% trên một món có lãi gộp ban đầu 60%, bạn phải bán được số lượng tăng thêm tối thiểu 50% chỉ để giữ nguyên tổng tiền lãi như cũ (vì 60% giảm 20% còn 40%; 60/40 = 1.5).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Chạy chương trình giảm giá sốc vào cả giờ cao điểm Thứ 7 - Chủ nhật khiến khách quen trả tiền full bị mất bàn, làm doanh thu thực tế giảm sút.
- [!] Tính sai bài toán sản lượng khi giảm giá sâu: giảm giá 25% mà không tính xem cần tăng bao nhiêu % số khách mới bù lại được phần lãi bị mất.
- [!] Tổ chức bốc thăm trúng thưởng hoặc giảm giá lớn nhưng quên kiểm tra quy định thông báo Sở Công Thương theo Nghị định 81/2018/NĐ-CP & 128/2024/NĐ-CP.

### Checklist đầu ra bắt buộc
- [ ] Bảng tính thiết kế Combo theo mùa & Giờ thấp điểm (tính sẵn Food Cost % và Lãi gộp bằng tiền).
- [ ] Lịch khuyến mãi 12 tháng gắn với các dịp lễ và mùa vụ nguyên liệu tại Việt Nam.
- [ ] Kịch bản chạy chương trình Happy Hour / Afternoon Tea tăng doanh thu giờ vắng.
- [ ] Checklist kiểm tra tuân thủ pháp lý xúc tiến thương mại trước khi tung chiến dịch.
