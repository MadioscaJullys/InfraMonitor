def test_root_endpoint():
   
    from main import root

    resp = root()
    assert isinstance(resp, dict)
    assert resp.get("message", "").startswith("API INFRAMONITORTCC")
