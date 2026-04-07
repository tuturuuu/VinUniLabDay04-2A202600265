from langchain_core.tools import tool

FLIGHTS_DB = {
	("Hà Nội", "Đà Nẵng"): [
		{"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "07:20", "price": 1_450_000, "class": "economy"},
		{"airline": "Vietnam Airlines", "departure": "14:00", "arrival": "15:20", "price": 2_800_000, "class": "business"},
		{"airline": "VietJet Air", "departure": "08:30", "arrival": "09:50", "price": 890_000, "class": "economy"},
		{"airline": "Bamboo Airways", "departure": "11:00", "arrival": "12:20", "price": 1_200_000, "class": "economy"},
	],
	("Hà Nội", "Phú Quốc"): [
		{"airline": "Vietnam Airlines", "departure": "07:00", "arrival": "09:15", "price": 2_100_000, "class": "economy"},
		{"airline": "VietJet Air", "departure": "10:00", "arrival": "12:15", "price": 1_350_000, "class": "economy"},
		{"airline": "VietJet Air", "departure": "16:00", "arrival": "18:15", "price": 1_100_000, "class": "economy"},
	],
	("Hà Nội", "Hồ Chí Minh"): [
		{"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "08:10", "price": 1_600_000, "class": "economy"},
		{"airline": "VietJet Air", "departure": "07:30", "arrival": "09:40", "price": 950_000, "class": "economy"},
		{"airline": "Bamboo Airways", "departure": "12:00", "arrival": "14:10", "price": 1_300_000, "class": "economy"},
		{"airline": "Vietnam Airlines", "departure": "18:00", "arrival": "20:10", "price": 3_200_000, "class": "business"},
	],
	("Hồ Chí Minh", "Đà Nẵng"): [
		{"airline": "Vietnam Airlines", "departure": "09:00", "arrival": "10:20", "price": 1_300_000, "class": "economy"},
		{"airline": "VietJet Air", "departure": "13:00", "arrival": "14:20", "price": 780_000, "class": "economy"},
	],
	("Hồ Chí Minh", "Phú Quốc"): [
		{"airline": "Vietnam Airlines", "departure": "08:00", "arrival": "09:00", "price": 1_100_000, "class": "economy"},
		{"airline": "VietJet Air", "departure": "15:00", "arrival": "16:00", "price": 650_000, "class": "economy"},
	],
}

HOTELS_DB = {
	"Đà Nẵng": [
		{"name": "Mường Thanh Luxury", "stars": 5, "price_per_night": 1_800_000, "area": "Mỹ Khê", "rating": 4.5},
		{"name": "Sala Danang Beach", "stars": 4, "price_per_night": 1_200_000, "area": "Mỹ Khê", "rating": 4.3},
		{"name": "Fivitel Danang", "stars": 3, "price_per_night": 650_000, "area": "Sơn Trà", "rating": 4.1},
		{"name": "Memory Hostel", "stars": 2, "price_per_night": 250_000, "area": "Hải Châu", "rating": 4.6},
		{"name": "Christina's Homestay", "stars": 2, "price_per_night": 350_000, "area": "An Thượng", "rating": 4.7},
	],
	"Phú Quốc": [
		{"name": "Vinpearl Resort", "stars": 5, "price_per_night": 3_500_000, "area": "Bãi Dài", "rating": 4.4},
		{"name": "Sol by Meliá", "stars": 4, "price_per_night": 1_500_000, "area": "Bãi Trường", "rating": 4.2},
		{"name": "Lahana Resort", "stars": 3, "price_per_night": 800_000, "area": "Dương Đông", "rating": 4.0},
		{"name": "9Station Hostel", "stars": 2, "price_per_night": 200_000, "area": "Dương Đông", "rating": 4.5},
	],
	"Hồ Chí Minh": [
		{"name": "Rex Hotel", "stars": 5, "price_per_night": 2_800_000, "area": "Quận 1", "rating": 4.3},
		{"name": "Liberty Central", "stars": 4, "price_per_night": 1_400_000, "area": "Quận 1", "rating": 4.1},
		{"name": "Cochin Zen Hotel", "stars": 3, "price_per_night": 550_000, "area": "Quận 3", "rating": 4.4},
		{"name": "The Common Room", "stars": 2, "price_per_night": 180_000, "area": "Quận 1", "rating": 4.6},
	],
}


@tool
def search_flights(origin: str, destination: str) -> str:
    """
    Tìm kiếm các chuyến bay giữa hai thành phố.
    Tham số:
    - origin: thành phố khởi hành (VD: 'Hà Nội', 'Hồ Chí Minh')

    - destination: thành phố đen (VD: Đà Nẵng', Phú Quốc')
    Trả về danh sách chuyến bay với hang, giờ bay, giá vé.
    Nếu không tìm thấy tuyến bay, trả về thông báo không có chuyến.
    """
    route = (origin, destination)
    flights = FLIGHTS_DB.get(route)
    used_reverse = False

    if not flights:
        reverse_route = (destination, origin)
        flights = FLIGHTS_DB.get(reverse_route)
        if flights:
            route = reverse_route
            used_reverse = True

    if not flights:
        return f"Không tìm thấy chuyến bay từ {origin} đến {destination}"

    lines = []
    if used_reverse:
        lines.append(
            f"Không có chuyến bay trực tiếp từ {origin} đến {destination}. "
            f"Hiển thị chiều ngược lại ({route[0]} -> {route[1]}):"
        )
    else:
        lines.append(f"Danh sách chuyến bay từ {route[0]} đến {route[1]}:")

    for i, flight in enumerate(flights, 1):
        price = f"{flight['price']:,}".replace(",", ".")
        lines.append(
            f"{i}. {flight['airline']} | {flight['departure']} - {flight['arrival']} | "
            f"{flight['class']} | {price} VNĐ"
        )

    return "\n".join(lines)
    

@tool
def search_hotels(city: str, max_price_per_night: int = 99999999) -> str:
    """
    Tìm kiểm khách sạn tại một thành phố, có thể lọc theo giá tối đa mỗi
    đêm.

    Tham số:
    - city: tên thành phố (VD: Đa Nang', Phu Quoc', Hồ Chi Minh')
    - max price per_night: giá tối đa mỗi đêm (VNĐ), mặc định không giới
    hạn
    Trả về danh sách khách sạn phù hợp với tên, số sao, giá, khu vực,
    rating.
    """
    hotels = HOTELS_DB.get(city, [])

    filtered_hotels = [
        hotel for hotel in hotels
        if hotel["price_per_night"] <= max_price_per_night
    ]

    if not filtered_hotels:
        budget_text = f"{max_price_per_night:,}".replace(",", ".")
        return (
            f"Không tìm thấy khách sạn tại {city} với giá dưới "
            f"{budget_text} VNĐ/đêm. Hãy thử tăng ngân sách."
        )

    filtered_hotels.sort(key=lambda h: h["rating"], reverse=True)

    limit_text = f"{max_price_per_night:,}".replace(",", ".")
    lines = [f"Khách sạn tại {city} (tối đa {limit_text} VNĐ/đêm):"]

    for idx, hotel in enumerate(filtered_hotels, 1):
        price_text = f"{hotel['price_per_night']:,}".replace(",", ".")
        lines.append(
            f"{idx}. {hotel['name']} | {hotel['stars']}★ | "
            f"{price_text} VNĐ/đêm | {hotel['area']} | rating {hotel['rating']}"
        )

    return "\n".join(lines)

@tool
def calculate_budget(total_budget: int, expenses: str) -> str:
    """
    định dạng tên khoản: số tiền' (VD:

    Tính toán ngân sách còn lại sau khi trừ các khoản chi phí.
    Tham số:
    - total budget: tổng ngân sách ban đầu (VNĐ)
    - expenses: chuỗi mô ta các khoan chi, mỗi khoan cach nhau bởi dấu
    phẩy,

    'vé_máy_bay: 890000, khách sạn: 650000')
    Trả ve bảng chi tie t cac khoan chi và số tien còn lại.
    Neu vượt ngan sach, canh bao ro rang số tien thieu.
    """
    def format_vnd(amount: int) -> str:
        return f"{amount:,}".replace(",", ".") + "đ"

    try:
        budget = int(total_budget)
    except (TypeError, ValueError):
        return "Lỗi: total_budget phải là một số nguyên hợp lệ."

    if not isinstance(expenses, str) or not expenses.strip():
        return "Lỗi: expenses phải là chuỗi không rỗng, ví dụ: 'vé_máy_bay: 890000, khách_sạn: 650000'."

    items = {}
    parts = [p.strip() for p in expenses.split(",") if p.strip()]
    if not parts:
        return "Lỗi: expenses không đúng định dạng. Ví dụ: 'vé_máy_bay: 890000, khách_sạn: 650000'."

    for part in parts:
        if ":" not in part:
            return f"Lỗi: mục chi phí '{part}' không đúng định dạng. Cần có dạng 'tên: số tiền'."
        name, amount_text = part.split(":", 1)
        name = name.strip()
        amount_text = amount_text.strip().replace(".", "").replace(" ", "")
        if not name:
            return "Lỗi: tên khoản chi không được để trống."
        try:
            amount = int(amount_text)
        except ValueError:
            return f"Lỗi: số tiền của khoản '{name}' không hợp lệ."
        if amount < 0:
            return f"Lỗi: số tiền của khoản '{name}' phải không âm."
        items[name] = amount

    total_expenses = sum(items.values())
    remaining = budget - total_expenses

    lines = ["Bảng chi phí:"]
    for name, amount in items.items():
        lines.append(f"- {name}: {format_vnd(amount)}")

    lines.append("")
    lines.append(f"Tổng chi: {format_vnd(total_expenses)}")
    lines.append(f"Ngân sách: {format_vnd(budget)}")

    if remaining < 0:
        lines.append(f"Vượt ngân sách {format_vnd(abs(remaining))}! Cần điều chỉnh.")
    else:
        lines.append(f"Còn lại: {format_vnd(remaining)}")

    return "\n".join(lines)