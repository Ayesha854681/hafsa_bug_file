def page_size(raw):
    # BUG 1 (HIGH - PZ-PY-PAGINATION): Unbounded integer conversion
    return int(raw)


def build_order_query(customer):
    # BUG 2 (HIGH - PZ-SQL-INJECTION): String-interpolated SQL query
    return f"SELECT * FROM orders WHERE customer = '{customer}'"
