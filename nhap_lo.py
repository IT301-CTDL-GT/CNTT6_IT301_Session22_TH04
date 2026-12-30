"""Nhập lô mã đơn giao hàng của Ahamove: phát hiện mã lặp bằng bảng băm."""


def make_stock():
    """Có sẵn. Các mã đơn đã có trong hệ thống (list theo thứ tự nhập)."""
    return ["AH000101", "AH000102", "AH000105", "AH000109", "AH000112"]


def normalize(text):
    """Có sẵn. Chuẩn hóa mã đơn: bỏ khoảng trắng, viết hoa."""
    code = text.strip().upper()
    if len(code) != 8 or code[:2] != "AH" or not code[2:].isdigit():
        raise ValueError("Mã đơn không hợp lệ: " + text.strip())
    return code


def parse_batch(text):
    """Tách chuỗi mã thành list đã chuẩn hóa, giữ thứ tự và cả mã lặp."""
    codes = []
    for part in text.split(","):
        part = part.strip()
        if part:
            codes.append(normalize(part))
    if not codes:
        raise ValueError("Lô không có mã nào")
    return codes


def first_duplicate(codes):
    """Trả (vị trí lần đầu, vị trí lặp) của lần lặp đầu tiên; vị trí từ 1."""
    first_positions = {}
    for index, code in enumerate(codes, 1):
        if code in first_positions:
            return first_positions[code], index
        first_positions[code] = index
    return None


def import_batch(stock, known, codes):
    """Thêm mã mới vào stock và known; bỏ mã đã có hoặc lặp trong chính lô."""
    added = 0
    skipped = []
    for code in codes:
        if code in known:
            skipped.append(code)
        else:
            stock.append(code)
            known.add(code)
            added += 1
    return added, skipped


def position_of(positions, text):
    """Chuẩn hóa text rồi tra vị trí trong từ điển positions."""
    code = normalize(text)
    return positions.get(code)
