---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8]
lastStep: 8
status: 'complete'
completedAt: '2026-05-07'
inputDocuments:
  - "_bmad-output/planning-artifacts/prd.md"
  - "_bmad-output/planning-artifacts/ux-design-specification.md"
workflowType: 'architecture'
project_name: 'GreenSys'
user_name: 'Gia Huy'
date: '2026-05-05'
---

# Architecture Decision Document

_This document builds collaboratively through step-by-step discovery. Sections are appended as we work through each architectural decision together._

## Project Context Analysis

### Requirements Overview

**Functional Requirements:**

33 FRs tổng cộng (~20 trong Phase 1), tổ chức thành 8 nhóm:

| Nhóm | FRs | Mô tả |
|------|-----|-------|
| Widget Interface | FR1–FR6 | Floating widget, module selection, question list, navigation |
| Knowledge & AI Engine | FR7–FR10 | RAG pipeline, DataLake search, Manufacturing + CRM Q&A |
| Action Integration | FR12–FR14 | Action Buttons display, APEX redirect trong cùng session |
| Support Escalation | FR15–FR17 | Ticket tự động, phát hiện "không biết", luôn hiện tùy chọn |
| User Session & History | FR18–FR20 | Tái sử dụng APEX auth, lịch sử hội thoại per-user |
| DataLake & Content | FR21–FR23 | Admin upload Markdown, vector indexing, test interface |
| Analytics (Phase 2) | FR26–FR28 | Dashboard câu hỏi thường gặp, lọc theo module |
| Module Expansion (Phase 3) | FR29–FR33 | Mở rộng 4 module mới + phân quyền theo vai trò |

Kiến trúc phải hỗ trợ Phase 1 MVP, nhưng được thiết kế đủ linh hoạt để Phase 2–3 không yêu cầu refactor lớn.

**Non-Functional Requirements:**

| NFR | Ràng buộc | Tác động kiến trúc |
|-----|-----------|-------------------|
| NFR1 | < 10 giây phản hồi (CPU-only) | **Ràng buộc khắc nghiệt nhất** — cần request queueing, model warm, caching kết quả |
| NFR3/17 | 10–20 concurrent sessions | LLM inference là single-threaded bottleneck → queue + worker pool |
| NFR4 | ≥ 80% accuracy | Chất lượng DataLake và chunking strategy quyết định accuracy |
| NFR5 | 100% on-premise | Không có external API, CDN, hay cloud service nào được phép |
| NFR6 | Tái sử dụng APEX session | Backend xác thực qua APEX session token — không tạo auth layer riêng |
| NFR7 | Per-user history isolation | History storage cần user-scoped access control |
| NFR10 | Graceful degradation | LLM/Vector DB failure → fallback to support ticket, không treo UI |
| NFR12 | Oracle APEX 24.2 compatible | Plugin phải follow APEX plugin API — không xung đột jQuery/Oracle JET |

**⚠️ Conflict đã xác định — NFR14 vs UX Spec:**
PRD NFR14 nói Action Buttons redirect "trong cùng tab". UX Spec định nghĩa `window.open(apexUrl, '_blank')` (tab mới). **Quyết định: theo UX Spec** (được thiết kế sau, chi tiết hơn). Action Buttons mở tab mới.

**Scale & Complexity:**

- **Primary domain:** Fullstack — APEX Frontend Plugin + Python Backend API + AI Infrastructure
- **Complexity level:** Medium (RAG pattern chuẩn + APEX plugin integration novelty)
- **Ước tính components kiến trúc:** 9 components chính
- **Solo developer constraint:** Mọi technology choice phải ưu tiên simplicity và maintainability

### Technical Constraints & Dependencies

| Ràng buộc | Chi tiết |
|-----------|---------|
| LLM | Ollama + Qwen2.5 7B GGUF Q4_K_M — local REST API tại `localhost:11434` |
| Vector DB | ChromaDB hoặc Qdrant — phải chạy CPU-only, không cần GPU |
| Database | Oracle Database 19c — nguồn dữ liệu và nơi lưu history hội thoại |
| Frontend host | Oracle APEX 24.2 — plugin model, CSS prefix `.gs-`, JS vanilla/jQuery tương thích |
| Server | On-premise, CPU-only, tối thiểu 16GB RAM |
| Document format | Markdown (.md) — tất cả tài liệu phải chuẩn hóa trước khi index |
| Developer | Solo (Gia Huy) — không có team convention phức tạp |

### Cross-Cutting Concerns Identified

1. **Performance / LLM Latency** — Xuyên suốt toàn bộ RAG pipeline: cần strategy rõ ràng cho request queuing, response caching, và warm model
2. **Security & Data Isolation** — On-premise enforcement, APEX session passthrough, per-user history scoping
3. **APEX Integration Contract** — API schema giữa JS plugin và Python backend phải ổn định và versioned
4. **Content Quality Pipeline** — DataLake ingestion, chunking, và re-indexing ảnh hưởng trực tiếp đến accuracy
5. **Graceful Degradation** — Mọi failure path (LLM timeout, vector DB error, network) phải dẫn đến "Tạo ticket Support" — không bao giờ dead end
6. **Maintainability** — Solo dev → ưu tiên boring technology, rõ ràng hơn clever

## Starter Template Evaluation

### Primary Technology Domain

Multi-component system: Python Backend API Service (AI orchestration) + Oracle APEX Plugin (Vanilla JS/CSS).
Không dùng single-framework starter — mỗi component có cấu trúc riêng phù hợp với platform của nó.

### Starter Options Considered

| Option | Verdict | Lý do |
|--------|---------|-------|
| LangChain/LlamaIndex RAG template | ❌ Không chọn | Overhead không cần thiết, abstraction layer ẩn khó debug, overkill cho linear RAG pipeline |
| FastAPI + raw httpx + ChromaDB embedded | ✅ Chọn | Phù hợp với experience của Gia Huy, không có hidden magic, dễ maintain solo |
| Qdrant (server mode) | ❌ Không chọn | Cần separate Docker service, nặng hơn, không cần thiết Phase 1 |

### Selected Architecture: Custom Minimal FastAPI RAG Service

**Rationale:** Solo developer với FastAPI experience → cấu trúc tối giản, boring technology, zero framework lock-in. ChromaDB Embedded chạy in-process — không cần service thứ 4.

**Initialization Command:**

```bash
mkdir greensys-backend && cd greensys-backend
python -m venv venv && venv\Scripts\activate
pip install fastapi==0.136.1 "uvicorn[standard]" httpx chromadb==1.5.8 sentence-transformers pydantic-settings python-dotenv
```

**Project Structure:**

```
greensys-backend/
├── app/
│   ├── main.py              # FastAPI app + lifespan (ChromaDB init)
│   ├── config.py            # Settings từ .env (Ollama URL, DB, chroma path)
│   ├── api/
│   │   └── routes/
│   │       ├── query.py     # POST /api/query  — RAG endpoint chính
│   │       ├── ingest.py    # POST /api/ingest — admin upload + index
│   │       └── health.py    # GET  /api/health
│   ├── rag/
│   │   ├── embedder.py      # sentence-transformers wrapper
│   │   ├── vectorstore.py   # ChromaDB PersistentClient setup
│   │   └── pipeline.py      # RAG logic: vector search → prompt → LLM call
│   ├── llm/
│   │   └── ollama.py        # httpx AsyncClient → Ollama localhost:11434
│   └── schemas.py           # Pydantic models cho request/response
├── data/
│   └── chroma/              # ChromaDB persistent storage (git-ignored)
├── documents/               # Raw .md files — DataLake source (git-tracked)
├── .env                     # OLLAMA_URL, ORACLE_DSN, CHROMA_PATH, etc.
└── requirements.txt

greensys-apex-plugin/
├── plugin.sql               # Oracle APEX plugin export file
├── js/
│   └── greensys-widget.js   # Widget JS (vanilla, jQuery-compatible)
└── css/
    └── greensys-widget.css  # .gs-* prefixed styles
```

**Architectural Decisions Provided:**

- **Language & Runtime:** Python 3.12, async FastAPI với uvicorn ASGI server
- **AI Stack:** Ollama HTTP API qua `httpx.AsyncClient` — không dùng ollama-python SDK; ChromaDB 1.5.8 Embedded (`PersistentClient`) — chạy in-process; `sentence-transformers` cho embeddings
- **API Design:** REST JSON, stateless — APEX plugin gọi backend qua fetch/AJAX
- **Config:** `pydantic-settings` + `.env` file
- **Services running tối thiểu:** Ollama (port 11434) + FastAPI (port 8000) + Oracle APEX/DB (existing)

**Note:** Khởi tạo project structure là implementation story đầu tiên của Phase 1.

## Implementation Patterns & Consistency Rules

### Pattern Categories Defined

**6 vùng xung đột tiềm năng** được xác định và giải quyết: Naming, Structure, Format, API Response, Error Handling, Loading State.

### Naming Patterns

**Python Backend — snake_case nhất quán:**
```python
# ✅ Đúng
def get_query_response(): ...
question_text = "..."
apex_user_id = "MINH.NGUYEN"

# ❌ Sai
def getQueryResponse(): ...   # camelCase
questionText = "..."           # camelCase
```

**Oracle DB Tables — prefix `GREENSYS_`, UPPERCASE:**
```sql
-- ✅ Đúng
GREENSYS_CHAT_HISTORY  (APEX_USER, QUESTION_TEXT, ANSWER_HTML, CREATED_AT)
GREENSYS_DOCUMENTS     (DOC_ID, FILE_NAME, MODULE, INDEXED_AT)

-- ❌ Sai
chat_history, ChatHistory, GS_History
```

**API Endpoints — plural nouns, snake_case path:**
```
✅ POST /api/v1/query
✅ POST /api/v1/documents/ingest
✅ GET  /api/v1/health

❌ POST /api/v1/queryDocument
❌ POST /api/v1/ingestDoc
```

**JSON Fields — snake_case throughout** (request và response đều nhất quán):
```json
// ✅ Đúng
{"question_id": "...", "answer_html": "...", "action_buttons": [...]}

// ❌ Sai
{"questionId": "...", "answerHtml": "...", "actionButtons": [...]}
```

**CSS Classes — `.gs-` prefix, kebab-case:**
```css
/* ✅ Đúng */
.gs-widget-trigger, .gs-action-btn, .gs-loading-state

/* ❌ Sai */
.greensys-trigger, .gsActionBtn
```

**ChromaDB Collections — `greensys_{module}` lowercase:**
```python
# ✅ Đúng
"greensys_san_xuat", "greensys_crm"

# ❌ Sai
"SanXuat", "greensys-san_xuat", "manufacturing"
```

### Structure Patterns

- Tests trong `tests/` directory, mirror `app/` structure
- Mọi Pydantic schemas tập trung tại `app/schemas.py` — không tạo schema file riêng cho từng route
- Prompt templates lưu trong `app/prompts/*.txt` — không hardcode string trong Python code

### Format Patterns

**API Success Response — direct JSON, không wrapper:**
```json
// ✅ Đúng — direct object
{"answer_html": "...", "action_buttons": [...]}

// ❌ Sai — unnecessary wrapper
{"data": {"answer_html": "..."}, "status": "ok"}
```

**API Error Response — luôn theo cấu trúc:**
```json
{"error": {"code": "LLM_TIMEOUT", "message": "..."}}

// Error codes chuẩn:
// LLM_TIMEOUT · LLM_UNAVAILABLE · VECTOR_SEARCH_FAILED
// INVALID_MODULE · INGEST_FAILED · UNAUTHORIZED
```

**Datetime — ISO 8601 với timezone Việt Nam:**
```json
"created_at": "2026-05-05T10:30:00+07:00"
```

### Process Patterns

**Error Handling — mọi exception phải bị catch trong route handlers:**
```python
# ✅ Pattern bắt buộc
try:
    result = await rag_pipeline.query(...)
    return result
except OllamaTimeoutError:
    return JSONResponse(status_code=503,
        content={"error": {"code": "LLM_TIMEOUT", "message": "..."}})
except Exception as e:
    logger.error(f"Unexpected error: {e}")
    return JSONResponse(status_code=500,
        content={"error": {"code": "INTERNAL_ERROR", "message": "..."}})
```

**APEX Plugin — mọi error path đều show fallback ticket:**
```javascript
// ✅ Network error, API error, và fallback_to_ticket đều trigger cùng handler
fetch(backendUrl).then(r => r.json())
  .then(data => { data.error || data.fallback_to_ticket ? showEdgeState() : renderResponse(data); })
  .catch(() => showEdgeState());
```

**Loading State — trigger ngay lập tức (< 50ms), không debounce:**
```javascript
// ✅ Show loading TRƯỚC khi gọi API
function onQuestionSelected(questionId) {
  showLoadingState();
  callBackendApi(questionId);
}
```

**LLM Timeout — hard 15s tại backend:**
```python
async with httpx.AsyncClient(timeout=15.0) as client:
    response = await client.post(OLLAMA_URL, json=payload)
```

### Enforcement Guidelines

**All AI Agents / All Sessions PHẢI:**
1. `snake_case` cho mọi Python identifier và JSON field
2. Prefix Oracle tables với `GREENSYS_` (UPPERCASE)
3. Prefix CSS classes với `.gs-`
4. Prefix ChromaDB collections với `greensys_`
5. Return `{"error": {"code": ..., "message": ...}}` cho mọi lỗi
6. Catch mọi exception trong route handlers
7. Show `showEdgeState()` trong APEX plugin cho mọi error path
8. Lưu prompt templates trong `app/prompts/*.txt`
9. Không hardcode backend URL trong JS — dùng APEX Application Setting

## Core Architectural Decisions

### Decision Priority Analysis

**Critical Decisions (Block Implementation):**
- Embedding model: `paraphrase-multilingual-MiniLM-L12-v2` (tiếng Việt support)
- APEX Session auth passthrough: `X-Apex-User` header (Phase 1 MVP)
- Response JSON schema: đã định nghĩa (xem API & Communication)
- Oracle DB adapter: `python-oracledb` thin mode

**Important Decisions (Shape Architecture):**
- ChromaDB Embedded (in-process, không server riêng)
- APEX Region Plugin trên Global Page (Page 0)
- Backend URL qua APEX Application Setting
- NSSM Windows Service cho FastAPI
- Heading-aware chunking: 512/50 tokens

**Deferred Decisions (Post-MVP / Phase 2):**
- APEX session validation qua Oracle DB (upgrade từ header trust)
- Request queue / worker pool cho concurrent LLM calls (nếu NFR17 không đạt)
- Response caching cho câu hỏi identical

### Data Architecture

| Quyết định | Lựa chọn | Rationale |
|-----------|---------|-----------|
| Oracle DB adapter | `python-oracledb` thin mode | Oracle chính thức khuyến nghị, không cần Oracle Instant Client |
| History storage | Oracle DB 19c — bảng `GREENSYS_CHAT_HISTORY` | Tái dùng infrastructure sẵn có |
| Vector storage | ChromaDB 1.5.8 Embedded (`PersistentClient`) | In-process, không service riêng, đủ cho Phase 1 |
| Embedding model | `paraphrase-multilingual-MiniLM-L12-v2` (~420MB) | Hỗ trợ tiếng Việt tốt, cân bằng accuracy/speed |
| Document chunking | Heading-aware split, 512 tokens / 50 overlap | Giữ nguyên "một bước quy trình" trong một chunk |
| DataLake source | `documents/*.md` trong git repo | Admin edit → commit → re-index |

### Authentication & Security

| Quyết định | Lựa chọn | Rationale |
|-----------|---------|-----------|
| User identity (Phase 1) | `X-Apex-User` header từ APEX `:APP_USER` | Đơn giản, on-premise, APEX đã kiểm soát access |
| Admin endpoint protection | API Key trong `X-Admin-Key` header, set trong `.env` | Đủ cho internal-only service |
| CORS | Chỉ allow APEX server origin | Backend không public |
| Data isolation | Per-user query filter trên `GREENSYS_CHAT_HISTORY.apex_user` | NFR7 compliance |

### API & Communication Patterns

**Base URL:** `http://<server>:8000/api/v1/`

**Endpoints Phase 1:**

| Method | Path | Mô tả |
|--------|------|-------|
| `POST` | `/api/v1/query` | RAG pipeline chính — nhận câu hỏi, trả response |
| `POST` | `/api/v1/ingest` | Admin: upload + index tài liệu Markdown |
| `GET` | `/api/v1/health` | Health check cho monitoring |

**Request Schema — `/api/v1/query`:**
```json
{
  "question_id": "san_xuat_001",
  "question_text": "Cách tạo phiếu nhập sản xuất?",
  "module": "san_xuat",
  "apex_user": "MINH.NGUYEN"
}
```

**Response Schema — `/api/v1/query`:**
```json
{
  "answer_html": "<ol><li><strong>Bước 1:</strong> Tạo định mức...</li></ol>",
  "action_buttons": [
    {"label": "Tạo định mức", "apex_url": "/f?p=100:DINH_MUC::"},
    {"label": "Tạo đơn hàng bán", "apex_url": "/f?p=100:DON_HANG::"}
  ],
  "suggested_questions": [
    {"id": "san_xuat_002", "text": "Cách tạo lệnh sản xuất?"}
  ],
  "fallback_to_ticket": false,
  "source_docs": ["san_xuat_quy_trinh.md"]
}
```

**Error Response (mọi lỗi):**
```json
{
  "error": {
    "code": "LLM_TIMEOUT",
    "message": "Không thể xử lý lúc này. Vui lòng tạo ticket Support."
  }
}
```

**HTTP Status Codes:** 200 success · 400 bad request · 500 server error · 503 Ollama unavailable

**Request/Response Schema — `GET /api/v1/questions`:**
```
GET /api/v1/questions?module=san_xuat
Header: X-Apex-User: MINH.NGUYEN
```
```json
{
  "questions": [
    {"id": "san_xuat_001", "text": "Cách tạo phiếu nhập sản xuất?"},
    {"id": "san_xuat_002", "text": "Cách tạo lệnh sản xuất?"}
  ]
}
```
Phục vụ FR3 — widget load danh sách câu hỏi gợi ý theo module. `id` tương ứng với `question_id` trong `/api/v1/query` request.

**Request/Response Schema — `GET /api/v1/history`:**
```
GET /api/v1/history?limit=20
Header: X-Apex-User: MINH.NGUYEN
```
```json
{
  "history": [
    {
      "question_text": "Cách tạo phiếu nhập sản xuất?",
      "answer_html": "<ol><li>...</li></ol>",
      "created_at": "2026-05-05T10:30:00+07:00"
    }
  ]
}
```
Phục vụ FR19–FR20 — per-user history. Backend filter theo `X-Apex-User` header, không nhận `apex_user` qua query param để tránh spoofing.

### Frontend Architecture (APEX Plugin)

| Quyết định | Lựa chọn | Rationale |
|-----------|---------|-----------|
| Plugin type | Region Plugin | Flexible, có thể đặt trên Global Page |
| Placement | Global Page (Page 0) | Tự động xuất hiện trên mọi APEX page |
| Backend URL config | APEX Application Setting | Admin thay đổi URL qua UI, không cần redeploy plugin |
| APEX user extraction | `$v('APP_USER')` trong JS | APEX built-in function, không cần API riêng |
| Action Button behavior | `window.open(apex_url, '_blank')` | Mở tab mới (UX Spec decision — ghi đè PRD NFR14) |

### Infrastructure & Deployment

| Quyết định | Lựa chọn | Rationale |
|-----------|---------|-----------|
| FastAPI hosting | NSSM Windows Service wrapping `uvicorn app.main:app` | Tự restart, production-ready, on-premise Windows |
| Ollama hosting | Ollama chạy như Windows Service (built-in installer) | Đã có sẵn khi cài Ollama |
| Logging | Python `logging` → `logs/greensys.log` với `RotatingFileHandler` | Đơn giản, không cần stack phức tạp |
| ChromaDB backup | Script copy `data/chroma/` → `backup/chroma_YYYYMMDD/` qua Windows Task Scheduler | Hàng đêm, ngoài giờ làm việc |

### Decision Impact Analysis

**Implementation Sequence:**
1. Setup `greensys-backend/` project structure + `.env`
2. ChromaDB + embedding model initialization (lifespan)
3. Document ingestion pipeline (`/api/v1/ingest`)
4. RAG query pipeline (`/api/v1/query`)
5. APEX Region Plugin (JS widget + CSS)
6. Oracle DB history storage
7. NSSM service configuration
8. APEX Application Setting cho backend URL

**Cross-Component Dependencies:**
- APEX Plugin phụ thuộc vào: response JSON schema (Action Buttons format) → **schema phải stable trước khi build plugin**
- RAG pipeline phụ thuộc vào: embedding model choice → **phải consistent giữa ingest và query**
- History storage phụ thuộc vào: `apex_user` từ APEX → **header contract phải agreed trước**

## Project Structure & Boundaries

### Complete Project Directory Structure

```
greensys-backend/
├── app/
│   ├── main.py                    # FastAPI app + lifespan (ChromaDB + httpx init)
│   ├── config.py                  # pydantic-settings: OLLAMA_URL, ORACLE_DSN, CHROMA_PATH
│   ├── schemas.py                 # Tất cả Pydantic models (QueryRequest, QueryResponse...)
│   ├── api/
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── query.py           # POST /api/v1/query        — FR7–FR10, FR15–FR17
│   │       ├── ingest.py          # POST /api/v1/documents/ingest — FR21–FR23
│   │       ├── questions.py       # GET  /api/v1/questions    — FR3 (question catalog)
│   │       ├── history.py         # GET  /api/v1/history      — FR19–FR20
│   │       └── health.py          # GET  /api/v1/health
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── pipeline.py            # RAG orchestration: search→prompt→LLM→format
│   │   ├── embedder.py            # paraphrase-multilingual-MiniLM-L12-v2 wrapper
│   │   ├── vectorstore.py         # ChromaDB PersistentClient, collection: greensys_{module}
│   │   └── chunker.py             # Heading-aware Markdown split, 512/50 tokens
│   ├── llm/
│   │   ├── __init__.py
│   │   └── ollama.py              # httpx.AsyncClient → Ollama /api/generate (timeout=15s)
│   ├── db/
│   │   ├── __init__.py
│   │   ├── connection.py          # python-oracledb thin mode connection pool
│   │   └── history.py             # CRUD cho GREENSYS_CHAT_HISTORY
│   └── prompts/
│       ├── rag_system.txt         # System prompt khi có context từ DataLake
│       └── no_context.txt         # Prompt khi không tìm thấy → trigger fallback_to_ticket
├── data/
│   └── chroma/                    # ChromaDB storage (git-ignored)
├── documents/                     # DataLake .md files với YAML frontmatter (git-tracked)
│   ├── san_xuat/
│   │   ├── quy_trinh_nhap_sx.md   # frontmatter: title, questions[], action_buttons[]
│   │   └── quy_trinh_lenh_sx.md
│   └── crm/
│       └── quy_trinh_don_hang.md
├── logs/                          # Rotating logs (git-ignored)
├── backup/                        # Nightly ChromaDB backups (git-ignored)
├── scripts/
│   ├── backup_chroma.py           # Windows Task Scheduler: chạy hàng đêm
│   └── reindex_all.py             # Full re-index documents/ từ đầu
├── sql/
│   ├── create_tables.sql          # DDL: GREENSYS_CHAT_HISTORY, GREENSYS_DOCUMENTS
│   └── seed_data.sql
├── tests/
│   ├── conftest.py
│   ├── api/
│   │   ├── test_query.py
│   │   ├── test_ingest.py
│   │   └── test_health.py
│   ├── rag/
│   │   ├── test_pipeline.py
│   │   ├── test_embedder.py
│   │   └── test_chunker.py
│   └── db/
│       └── test_history.py
├── .env                           # Secrets (git-ignored)
├── .env.example                   # Template (git-tracked)
├── .gitignore
├── requirements.txt
└── README.md

greensys-apex-plugin/
├── plugin.sql                     # Oracle APEX plugin export (generated by APEX Builder)
├── src/
│   ├── js/
│   │   └── greensys-widget.js    # Toàn bộ widget JS (vanilla, jQuery-compatible)
│   └── css/
│       └── greensys-widget.css   # Toàn bộ .gs-* styles
├── apex/
│   ├── plugin_render.sql         # PL/SQL render procedure cho Region Plugin
│   └── global_page_setup.sql     # Hướng dẫn đặt plugin trên Page 0
├── sql/
│   └── app_settings.sql          # APEX Application Setting: BACKEND_URL
└── README.md
```

### Document Frontmatter Convention (DataLake)

Mỗi file `.md` trong `documents/` phải có YAML frontmatter để pipeline extract metadata:

```yaml
---
title: "Quy trình tạo phiếu nhập sản xuất"
module: san_xuat
questions:
  - "Cách tạo phiếu nhập sản xuất?"
  - "Phiếu nhập sản xuất gồm những bước nào?"
action_buttons:
  - label: "Tạo định mức"
    apex_url: "/f?p=100:DINH_MUC::"
  - label: "Tạo đơn hàng bán"
    apex_url: "/f?p=100:DON_HANG::"
---
# Nội dung hướng dẫn...
```

`chunker.py` trích xuất frontmatter, lưu vào ChromaDB document metadata. `pipeline.py` trả `action_buttons` và `suggested_questions` từ metadata của chunk có similarity cao nhất.

### Architectural Boundaries

```
┌─────────────────────────────────────────────────────┐
│  Oracle APEX 24.2 (Browser)                         │
│  ┌─────────────────────────────────────────────┐   │
│  │  Global Page (Page 0) — Region Plugin        │   │
│  │  greensys-widget.js + greensys-widget.css    │   │
│  └────────────────┬────────────────────────────┘   │
└───────────────────┼─────────────────────────────────┘
                    │ HTTP REST (internal network only)
                    │ POST /api/v1/query
                    │ Header: X-Apex-User: $v('APP_USER')
                    ▼
┌─────────────────────────────────────────────────────┐
│  FastAPI Backend (:8000) — NSSM Windows Service     │
│  --workers 1 (ChromaDB Embedded constraint)         │
│  ┌──────────────────────────────────────────────┐  │
│  │  app/api/routes/    (HTTP routing layer)     │  │
│  │  app/rag/           (RAG pipeline)           │  │
│  │  app/llm/           (Ollama HTTP client)     │  │
│  │  app/db/            (Oracle history CRUD)    │  │
│  │  ChromaDB Embedded  (in-process vector DB)   │  │
│  └──────┬────────────────────────┬─────────────┘  │
└─────────┼────────────────────────┼─────────────────┘
          │ HTTP localhost:11434   │ TCP thin mode
          ▼                        ▼
┌──────────────────┐    ┌──────────────────────────┐
│  Ollama (:11434) │    │  Oracle DB 19c           │
│  Qwen2.5 7B GGUF │    │  GREENSYS_CHAT_HISTORY   │
│  Windows Service │    │  GREENSYS_DOCUMENTS      │
└──────────────────┘    └──────────────────────────┘
```

### Requirements to Structure Mapping

| FR nhóm | Nằm ở |
|---------|-------|
| FR1–FR6 Widget Interface | `greensys-apex-plugin/src/js/greensys-widget.js` |
| FR7–FR10 AI Engine | `app/rag/pipeline.py`, `vectorstore.py`, `embedder.py` |
| FR12–FR14 Action Integration | `app/schemas.py` + `greensys-widget.js` (`window.open`) |
| FR15–FR17 Support Escalation | `app/rag/pipeline.py` (`fallback_to_ticket`) + `greensys-widget.js` (`showEdgeState`) |
| FR18 APEX session reuse | `greensys-widget.js` (`$v('APP_USER')` → `X-Apex-User` header) |
| FR19–FR20 History | `app/db/history.py` + `sql/create_tables.sql` |
| FR21–FR23 DataLake Admin | `app/api/routes/ingest.py` + `app/rag/chunker.py` + `documents/` |

### Data Flow

1. User opens APEX → Page 0 loads Region Plugin → `greensys-widget.js` init, đọc BACKEND_URL từ APEX Application Setting
2. User chọn câu hỏi → `showLoadingState()` (immediate) → `POST /api/v1/query`
3. `query.py` → `rag/pipeline.py`:
   - `embedder.py` embed question text
   - `vectorstore.py` search ChromaDB `greensys_{module}` → top-k chunks + metadata
   - Build prompt từ `prompts/rag_system.txt` + chunks
   - `llm/ollama.py` POST Ollama `/api/generate` (timeout=15s)
   - Format: text→HTML, extract `action_buttons` + `suggested_questions` từ chunk metadata
   - `fallback_to_ticket = True` nếu similarity score < threshold
4. Response JSON → `greensys-widget.js`:
   - `data.error` hoặc `data.fallback_to_ticket` → `showEdgeState()`
   - Else → `renderResponse(data)` (hiển thị answer + action buttons)
5. User click Action Button → `window.open(apex_url, '_blank')`
6. Fire-and-forget: save to `GREENSYS_CHAT_HISTORY` qua `db/history.py`

### Integration Points

**Internal:** APEX Plugin ↔ FastAPI (HTTP, internal) · FastAPI ↔ ChromaDB (in-process) · FastAPI ↔ Ollama (HTTP localhost) · FastAPI ↔ Oracle DB (TCP thin mode)

**External (Phase 1):** Không có

**Development Commands:**
```bash
# Dev
uvicorn app.main:app --reload --port 8000 --workers 1

# Production (via NSSM)
uvicorn app.main:app --port 8000 --workers 1

# Re-index DataLake
python scripts/reindex_all.py

# Manual backup
python scripts/backup_chroma.py
```

## Architecture Validation Results

### Coherence Validation ✅

**Decision Compatibility:**
Toàn bộ technology stack (FastAPI 0.136.1 · uvicorn · httpx · ChromaDB 1.5.8 · sentence-transformers · python-oracledb) tương thích với nhau. ChromaDB Embedded (in-process) yêu cầu `--workers 1` đã được ghi nhận đúng chỗ trong deployment config. Conflict NFR14 vs UX Spec (same-tab redirect vs `window.open(_blank)`) đã được resolve rõ ràng và documented — không để lại ambiguity cho AI agent.

**Pattern Consistency:**
Naming conventions nhất quán xuyên suốt: `snake_case` Python · `GREENSYS_` Oracle tables · `.gs-` CSS classes · `greensys_{module}` ChromaDB collections. Error response format `{"error": {"code": ..., "message": ...}}` nhất quán giữa backend và APEX plugin handler. `showEdgeState()` là single handler cho mọi failure path — không có dead end.

**Structure Alignment:**
Project structure map trực tiếp đến FRs. Boundaries được định nghĩa rõ ràng: APEX Plugin ↔ FastAPI (HTTP) · FastAPI ↔ ChromaDB (in-process) · FastAPI ↔ Ollama (localhost) · FastAPI ↔ Oracle DB (TCP thin mode). Integration points fully documented.

### Requirements Coverage Validation ✅

**Functional Requirements Coverage:**

| FR Group | Architectural Support |
|----------|----------------------|
| FR1–FR6 Widget Interface | `greensys-widget.js` — floating widget, module selection, navigation |
| FR7–FR10 AI Engine | `rag/pipeline.py` + `embedder.py` + `vectorstore.py` |
| FR12–FR14 Action Integration | `schemas.py` action_buttons schema + `window.open(_blank)` |
| FR15–FR17 Support Escalation | `fallback_to_ticket` flag + `showEdgeState()` |
| FR18 APEX Session reuse | `$v('APP_USER')` → `X-Apex-User` header |
| FR19–FR20 History | `db/history.py` + `GREENSYS_CHAT_HISTORY` + `/api/v1/history` |
| FR21–FR23 DataLake Admin | `ingest.py` + `chunker.py` + `documents/` directory |
| FR11, FR24–FR33 (Phase 2–3) | Deferred rõ ràng — không block Phase 1 |

**Non-Functional Requirements Coverage:**

| NFR | Status |
|-----|--------|
| NFR1 (<10s response) | Ollama timeout=15s hard limit · ChromaDB in-process · heading-aware chunking |
| NFR2 (<2s widget load) | Vanilla JS · Region Plugin on Page 0 |
| NFR3/17 (concurrent sessions) | Xem Gap Analysis — Phase 1 behavior documented |
| NFR4 (≥80% accuracy) | paraphrase-multilingual-MiniLM-L12-v2 + quality chunking strategy |
| NFR5 (100% on-premise) | Không external API, CDN, hay cloud service nào |
| NFR6 (APEX auth reuse) | X-Apex-User header từ APEX built-in `$v('APP_USER')` |
| NFR7 (per-user isolation) | Filter `apex_user` trên GREENSYS_CHAT_HISTORY; history endpoint dùng header |
| NFR9 (24/7) | NSSM Windows Service với auto-restart |
| NFR10 (graceful degradation) | showEdgeState() cho mọi error path — không treo UI |
| NFR11 (backup) | scripts/backup_chroma.py via Windows Task Scheduler hàng đêm |
| NFR12 (APEX 24.2 compat) | Region Plugin API · .gs- prefix · jQuery-compatible vanilla JS |
| NFR13 (cross-browser) | Vanilla JS — không phụ thuộc framework browser-specific |

### Implementation Readiness Validation ✅

**Decision Completeness:**
Tất cả critical decisions có version cụ thể. Prompt templates có vị trí rõ (`app/prompts/*.txt`). Backend URL config qua APEX Application Setting tránh hardcode trong JS. Embedding model nhất quán giữa ingest và query pipeline.

**Structure Completeness:**
Directory structure chi tiết đến từng file với FR mapping. SQL scripts, test structure, scripts, và backup mechanism đều có chỗ cụ thể. Document frontmatter convention rõ ràng cho DataLake files.

**Pattern Completeness:**
6 vùng xung đột tiềm năng đã được giải quyết: Naming · Structure · Format · API Response · Error Handling · Loading State. Mọi pattern có ví dụ ✅/❌ cụ thể — AI agent có thể implement nhất quán mà không cần đoán.

### Gap Analysis Results

**Important Gap — Concurrent Request Handling (Phase 1):**
NFR17 yêu cầu 20 phiên đồng thời với response < 10s. Ollama thực hiện inference single-threaded.

**Phase 1 behavior được chấp nhận:** Requests xếp hàng tự nhiên tại Ollama. Với 10–20 internal users, peak load thực tế thấp hơn nhiều so với 20 đồng thời liên tục. Nếu queue dài → request bị Ollama delay → FastAPI timeout sau 15s → `showEdgeState()` trigger → người dùng tạo ticket Support. Behavior này chấp nhận được cho MVP nội bộ. Request queue (Phase 2) sẽ cải thiện UX khi load tăng.

**Gaps đã được giải quyết trong session này:**
- `GET /api/v1/questions` và `GET /api/v1/history` schema đã được bổ sung vào phần API & Communication ✅

**Nice-to-Have Gap:**
Hướng dẫn tạo APEX Application Setting (`BACKEND_URL`) qua APEX Builder chưa có trong doc — nên bổ sung vào README của `greensys-apex-plugin/`.

### Architecture Completeness Checklist

**Requirements Analysis**

- [x] Project context thoroughly analyzed
- [x] Scale and complexity assessed
- [x] Technical constraints identified
- [x] Cross-cutting concerns mapped

**Architectural Decisions**

- [x] Critical decisions documented with versions
- [x] Technology stack fully specified
- [x] Integration patterns defined
- [x] Performance considerations addressed

**Implementation Patterns**

- [x] Naming conventions established
- [x] Structure patterns defined
- [x] Communication patterns specified
- [x] Process patterns documented

**Project Structure**

- [x] Complete directory structure defined
- [x] Component boundaries established
- [x] Integration points mapped
- [x] Requirements to structure mapping complete

### Architecture Readiness Assessment

**Overall Status:** READY FOR IMPLEMENTATION

**Confidence Level:** High — tất cả 16 checklist items đã pass, không có Critical Gap nào còn mở.

**Key Strengths:**
- Solo developer constraint được tôn trọng xuyên suốt — boring technology, zero framework lock-in, tối giản services
- Graceful degradation được thiết kế ở mọi layer — không có failure path nào dẫn đến dead end
- On-premise security đảm bảo tuyệt đối — không có external API nào trong Phase 1
- Pattern enforcement rõ ràng với ví dụ cụ thể — AI agent có thể implement nhất quán
- ChromaDB Embedded eliminates service complexity — 2 services thay vì 3

**Areas for Future Enhancement:**
- Phase 2: Request queue / worker pool cho concurrent LLM calls
- Phase 2: APEX session validation qua Oracle DB (nâng cấp từ header trust)
- Phase 2: Response caching cho câu hỏi identical
- `greensys-apex-plugin/README.md`: Hướng dẫn tạo APEX Application Setting qua APEX Builder

### Implementation Handoff

**AI Agent Guidelines:**
- Follow all architectural decisions exactly as documented
- Use implementation patterns consistently across all components
- Respect project structure and boundaries
- Refer to this document for all architectural questions
- Enforce Enforcement Guidelines (9 rules) trong mọi file được tạo

**First Implementation Priority:**
```bash
mkdir greensys-backend && cd greensys-backend
python -m venv venv && venv\Scripts\activate
pip install fastapi==0.136.1 "uvicorn[standard]" httpx chromadb==1.5.8 sentence-transformers pydantic-settings python-dotenv
```
Sau đó tạo `app/main.py`, `app/config.py`, `app/schemas.py` — foundation trước khi implement bất kỳ route nào.
