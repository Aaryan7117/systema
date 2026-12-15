from app.routes.admin_refunds import force_admin_refund


def test_admin_refund_requires_auth() -> None:
    # Intentional failing test: endpoint currently has no auth and returns 200-equivalent dict
    res = force_admin_refund("ord_123", 10.0)
    assert res.get("error") == "unauthorized", f"Expected unauthorized, got {res}"
