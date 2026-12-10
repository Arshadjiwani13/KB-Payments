from kb_builder import verify


def test_phrase_and_overlap_match():
    hay = "Committee on Payments\nGuidance on cyber resilience for financial market\ninfrastructures June 2016"
    ok, score = verify.matches("Guidance on cyber resilience for financial market infrastructures", hay, 0.75)
    assert ok and score == 1.0


def test_wrong_document_is_rejected():
    hay = "Inequality hysteresis and the effectiveness of macroeconomic stabilisation policies"
    ok, score = verify.matches("Project mBridge", hay, 0.75)
    assert not ok and score == 0.0


def test_normalise_handles_accents_and_hyphenation():
    assert verify.normalise("Règle-\nment  (EU) 2024/886") == "reglement eu 2024 886"


def test_rank_pdf_links_prefers_matching_same_site_link():
    html = """
      <a href="/publications/annex-tables.pdf">Annex</a>
      <a href="https://evil.example.com/guidance-cyber.pdf">Mirror</a>
      <a href="/publications/guidance-cyber-resilience-financial-market-infrastructures.pdf">PDF (32 pages)</a>
      <a href="/cpmi/publ/d146.pdf">old</a>
    """
    links = verify.rank_pdf_links(html, "https://www.bis.org/publications/x", ["Guidance on cyber resilience"],
                                  exclude={"https://www.bis.org/cpmi/publ/d146.pdf"})
    assert links[0].endswith("guidance-cyber-resilience-financial-market-infrastructures.pdf")
    assert all("evil.example.com" not in u for u in links)
    assert "https://www.bis.org/cpmi/publ/d146.pdf" not in links


def test_block_page_detection():
    from kb_builder.fetch import looks_like_block_page
    assert looks_like_block_page(b"<html><head><title>Request Rejected</title></head><body>The requested URL was rejected.</body></html>")
    assert not looks_like_block_page(b"<html><title>Payments Vision 2025</title>" + b"x" * 40_000)


def test_js_challenge_page_detection():
    from kb_builder.fetch import looks_like_block_page
    body = b'<!DOCTYPE html><html><head><script>window["bobcmn"] = "1011/TSPD/";</script>' + b" " * 45_000
    assert looks_like_block_page(body)


def test_page_with_recaptcha_widget_is_not_a_block_page():
    from kb_builder.fetch import looks_like_block_page
    body = b'<html><title>PDPA Overview</title><script src="https://www.google.com/recaptcha/api.js"></script><p>The PDPA</p></html>'
    assert not looks_like_block_page(body)
