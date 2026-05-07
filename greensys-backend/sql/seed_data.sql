-- Seed data placeholder
-- Questions are derived from document frontmatter in documents/ directory
-- and indexed into ChromaDB automatically via scripts/reindex_all.py.
-- No manual seed data required for the question catalog.

-- Verify tables exist:
SELECT COUNT(*) FROM GREENSYS_CHAT_HISTORY;
SELECT COUNT(*) FROM GREENSYS_DOCUMENTS;
