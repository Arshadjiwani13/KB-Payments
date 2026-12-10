"""Payments Knowledge Base Builder.

Downloads curated payment-industry reference documents, verifies that each
URL really returns the document it claims to, converts it to Markdown with
YAML front-matter, and writes a browsable, retrieval-ready library into the
repository (``knowledge-base/``).
"""

__version__ = "2.0.0"

# Bump when conversion output changes, so existing documents are re-converted.
CONVERTER_VERSION = "2.0"
