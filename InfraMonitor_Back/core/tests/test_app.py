def test_root_endpoint():
    # Call the root function directly to avoid TestClient/httpx compatibility issues in CI
    from main import root

    resp = root()
    assert isinstance(resp, dict)
    assert resp.get("message", "").startswith("API INFRAMONITORTCC")
