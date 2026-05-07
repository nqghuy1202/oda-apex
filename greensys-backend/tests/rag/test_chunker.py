from app.rag.chunker import parse_frontmatter, chunk_markdown


def test_parse_frontmatter_valid():
    content = "---\ntitle: Test\nmodule: san_xuat\n---\n# Body content"
    meta, body = parse_frontmatter(content)
    assert meta["title"] == "Test"
    assert meta["module"] == "san_xuat"
    assert "Body content" in body


def test_parse_frontmatter_missing():
    content = "# No frontmatter here"
    meta, body = parse_frontmatter(content)
    assert meta == {}
    assert body == content


def test_chunk_markdown_small_doc():
    text = "# Section\nThis is a small document with few words."
    chunks = chunk_markdown(text)
    assert len(chunks) == 1
    assert "small document" in chunks[0]


def test_chunk_markdown_splits_by_heading():
    text = "# Section 1\nContent one.\n## Section 2\nContent two."
    chunks = chunk_markdown(text)
    assert len(chunks) >= 2
