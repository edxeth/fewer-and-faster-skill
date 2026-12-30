def test_slug():
    from app.slug import slug
    assert slug("Blue") == "blue"
