"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    text = text.strip()

    if ":" not in text:
        return None

    parts = text.split(":")

    if len(parts) != 2:
        return None

    if len(parts[0]) != 2 or len(parts[1]) != 2:
        return None

    if not parts[0].isdigit() or not parts[1].isdigit():
        return None

    hour = int(parts[0])
    minute = int(parts[1])
    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        return None

    return hour


def count_by_hour(times):
    counts = [0] * 24
    invalid = 0
    for time in times:
        hour = parse_hour(time)

        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1

    return counts, invalid




def peak_hour_message(times):
    counts, invalid = count_by_hour(times)
    max_count = max(counts)

    if max_count == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    peak_hour = counts.index(max_count)

    return f"Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 ({max_count} đơn). Bỏ qua {invalid} dòng lỗi."


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
