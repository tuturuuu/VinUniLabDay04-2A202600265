# TEST 1
Bạn: Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.

TravelBuddy đang suy nghĩ. .. 
Trả lời trực tiếp

TravelBuddy: Chào bạn! Rất vui được hỗ trợ bạn trong kế hoạch du lịch. Để giúp bạn tốt hơn, bạn có thể cho mình biết thêm một chút về:

- Điểm đến bạn muốn khám phá (nếu có).
- Thời gian đi và về dự kiến.
- Ngân sách bạn dự định chi cho chuyến đi (tiền vé máy bay, khách sạn...).

Có thêm thông tin này, mình sẽ gợi ý cho bạn những lựa chọn thú vị hơn!

# TEST 2
Bạn: Tìm giúp tôi chuyến bay từ Hà Nội sang Đà Nẵng

TravelBuddy đang suy nghĩ. .. 
Gọi tool: search_flights ({'origin': 'Hà Nội', 'destination': 'Đà Nẵng'} ) 
Trả lời trực tiếp

TravelBuddy: Dưới đây là danh sách các chuyến bay từ Hà Nội đến Đà Nẵng:

| Hãng hàng không     | Giờ bay          | Hạng ghế    | Giá vé         |
|---------------------|------------------|-------------|-----------------|
| Vietnam Airlines     | 06:00 - 07:20    | Economy     | 1.450.000 VNĐ   |
| Vietnam Airlines     | 14:00 - 15:20    | Business     | 2.800.000 VNĐ  |
| VietJet Air          | 08:30 - 09:50    | Economy     | 890.000 VNĐ     |
| Bamboo Airways       | 11:00 - 12:20    | Economy     | 1.200.000 VNĐ   |

Gợi ý:
- Nếu bạn muốn tiết kiệm, chuyến bay VietJet Air lúc 08:30 là sự lựa chọn tốt nhất.
- Bạn có cần giúp đỡ thêm trong việc đặt vé hoặc tìm khách sạn ở Đà Nẵng không?

# TEST 3
Bạn: Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!

TravelBuddy đang suy nghĩ. .. 
Gọi tool: search_flights ({'origin': 'Hà Nội', 'destination': 'Phú Quốc'} ) 
Gọi tool: search_hotels ({'city': 'Phú Quốc', 'max_price_per_night': 2500000} ) 
Gọi tool: calculate_budget ({'total_budget': 5000000, 'expenses': 'vé_máy_bay: 2100000, khách_sạn: 3000000'} ) 
Trả lời trực tiếp

TravelBuddy: Tóm tắt nhu cầu:
- Xuất phát từ Hà Nội, đến Phú Quốc.
- Lưu trú 2 đêm, ngân sách 5 triệu.

Chuyến bay:
1. Vietnam Airlines | 07:00 - 09:15 | economy | **2.100.000 VNĐ**
2. VietJet Air | 10:00 - 12:15 | economy | **1.350.000 VNĐ**
3. VietJet Air | 16:00 - 18:15 | economy | **1.100.000 VNĐ**

Khách sạn:
1. 9Station Hostel | 2★ | **200.000 VNĐ/đêm** | Dương Đông | rating 4.5
2. Sol by Meliá | 4★ | **1.500.000 VNĐ/đêm** | Bãi Trường | rating 4.2
3. Lahana Resort | 3★ | **800.000 VNĐ/đêm** | Dương Đông | rating 4.0

Tổng chi phí ước tính:
- Nếu chọn chuyến bay Vietnam Airlines:
  - Vé máy bay: 2.100.000 VNĐ
  - Khách sạn (2 đêm 1.500.000 VNĐ): 3.000.000 VNĐ
  - **Tổng: 5.100.000 VNĐ** (vượt ngân sách 100.000 VNĐ)

Đề xuất điều chỉnh:
1. **Chọn chuyến bay VietJet Air (1.350.000 VNĐ)**:
   - Vé: 1.350.000 VNĐ
   - Khách sạn 2 đêm 200.000 VNĐ: 400.000 VNĐ
   - **Tổng: 1.350.000 + 400.000 = 1.750.000 VNĐ** (còn dư ngân sách).

2. **Thay đổi chỗ ở**:
   - Lahana Resort (800.000 VNĐ/đêm): 1.600.000 VNĐ cho 2 đêm.
   - Chọn chuyến bay VietJet Air (hơn 1 triệu).
   - **Tổng: 1.350.000 + 1.600.000 = 2.950.000 VNĐ** (còn dư ngân sách).

Lịch trình gợi ý ngắn:
- Ngày 1: Đến Phú Quốc, tham quan bãi Trường.
- Ngày 2: Khám phá các điểm du lịch nổi bật như Vinpearl Land, Dinh Cậu.

Gợi ý thêm:
- Chốt chuyến bay và khách sạn ngay để tránh hết chỗ.
- Có cần thêm thông tin về phương tiện di chuyển tại Phú Quốc không?

# TEST 4
Bạn: Tôi muốn đặt khách sạn

TravelBuddy đang suy nghĩ. .. 
Trả lời trực tiếp

TravelBuddy: Mình cần biết bạn muốn đặt khách sạn ở thành phố nào và ngân sách tối đa mỗi đêm là bao nhiêu để có thể giúp bạn tốt hơn nhé!

# TEST 5
Bạn: Giai cho tôi bài tập lập trình về linkedlist

TravelBuddy đang suy nghĩ. .. 
Trả lời trực tiếp

TravelBuddy: Xin lỗi, nhưng mình không thể giúp bạn với bài tập lập trình. Tuy nhiên, nếu bạn có câu hỏi về du lịch hoặc đặt phòng, mình rất sẵn sàng hỗ trợ!
