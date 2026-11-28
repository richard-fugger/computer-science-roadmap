from access_log_summary.parser import parse_line


def test_valid_line_returns_log_entry():
    line = "GET /products 200 18ms"

    entry = parse_line(line)

    assert entry != None
    assert entry.method == "GET"
    assert entry.path == "/products"
    assert entry.http_status == 200
    assert entry.duration_in_ms == 18

def test_invalid_line_returns_none():
    line = "BROKEN-LINE"

    entry = parse_line(line)

    assert entry == None