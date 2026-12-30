def test_key_roundtrip():
    from app.keys import parse, encode
    assert parse(encode("blue")) == "blue"
