---
stepsCompleted: ['step-01-init', 'step-02-discovery', 'step-02b-vision', 'step-02c-executive-summary', 'step-03-success', 'step-04-journeys', 'step-05-domain', 'step-06-innovation', 'step-07-project-type', 'step-08-scoping', 'step-09-functional', 'step-10-nonfunctional', 'step-11-polish', 'step-12-complete']
releaseMode: 'phased'
inputDocuments: []
workflowType: 'prd'
classification:
  projectType: 'web_app_enterprise_chatbot'
  domain: 'enterprise_ai_automation'
  complexity: 'medium'
  projectContext: 'greenfield'
  language: 'Vietnamese primary, English optional'
  infrastructure: 'on-premise CPU-only server, Ollama + Qwen2.5'
  phase1Scope: 'Manufacturing + CRM'
  targetUsers: 'internal users'
  platform: 'Oracle APEX 24.2 + Oracle Database 19c'
---

# Product Requirements Document - GreenSys

**Author:** Gia Huy
**Date:** 2026-05-05

## Executive Summary

GreenSys Digital Assistant là hệ thống trợ lý AI nội bộ nhúng trực tiếp vào Oracle APEX 24.2, cho phép người dùng nội bộ tự giải quyết vướng mắc nghiệp vụ và lỗi hệ thống mà không cần chờ phản hồi từ đội Support. Hệ thống vận hành on-premise với Local LLM (Ollama + Qwen2.5), đảm bảo toàn bộ dữ liệu bảo mật nội bộ. Phase 1 tập trung vào **Sản xuất** và **CRM** — 2 module có lượng câu hỏi support cao nhất.

**Người dùng mục tiêu:** Nhân viên nội bộ sử dụng Oracle APEX hàng ngày, đặc biệt người dùng mới chưa thành thạo nghiệp vụ.

**Vấn đề đang giải quyết:** Hệ thống phức tạp tạo tần suất hỏi support cao; lỗi phát sinh cần dev can thiệp trực tiếp — tạo điểm nghẽn cho cả người dùng lẫn đội kỹ thuật.

### What Makes This Special

GreenSys không chỉ là chatbot Q&A — đây là **"nhân viên support ảo luôn hiện diện"** hiểu ngữ cảnh hệ thống và hành động được. Khi người dùng hỏi về một thao tác, assistant không chỉ giải thích mà còn **hiển thị Action Buttons trực tiếp** (tạo đơn hàng, xem báo cáo, tạo phiếu...) để thực hiện ngay trong cùng giao diện. Kết hợp với DataLake chứa tài liệu nghiệp vụ và dữ liệu hệ thống thực tế, câu trả lời luôn chính xác và có ngữ cảnh — không phải câu trả lời chung chung.

## Project Classification

| Thuộc tính | Giá trị |
|-----------|---------|
| **Loại dự án** | Enterprise Internal Chatbot — nhúng vào Oracle APEX 24.2 |
| **Lĩnh vực** | Enterprise AI Automation (Sản xuất + CRM — Phase 1) |
| **Độ phức tạp** | Trung bình |
| **Bối cảnh** | Greenfield |
| **Hạ tầng AI** | On-premise, CPU-only — Ollama + Qwen2.5 7B (GGUF Q4_K_M) |
| **Ngôn ngữ** | Tiếng Việt chính, hỗ trợ tiếng Anh |
| **Database** | Oracle Database 19c |

## Success Criteria

### User Success

- Người dùng nhận câu trả lời trong **< 10 giây** sau khi chọn câu hỏi
- **70% câu hỏi support** được assistant giải quyết hoàn toàn không cần con người can thiệp (mục tiêu tháng 3)
- **80% câu hỏi support** được assistant giải quyết hoàn toàn (mục tiêu tháng 12)
- Người dùng mới tự thực hiện thao tác nghiệp vụ cơ bản trong module Sản xuất và CRM mà không cần gọi Support
- Người dùng cảm thấy tự tin khi sử dụng hệ thống — đặc biệt nhân viên mới

### Business Success

**Mốc 3 tháng:**
- Phòng Support không còn nhận câu hỏi nghiệp vụ cơ bản và hướng dẫn thao tác từ người dùng module Sản xuất + CRM
- Người dùng phản hồi tích cực về trải nghiệm hệ thống

**Mốc 12 tháng:**
- 80% tổng lượng câu hỏi support được xử lý tự động bởi GreenSys
- Hệ thống xử lý ổn định ~**500+ câu hỏi/ngày** (100 người dùng × 3–5 câu/ngày)

### Technical Success

- **Thời gian phản hồi:** < 10 giây/câu hỏi trên hạ tầng CPU-only (Ollama + Qwen2.5 7B Q4_K_M)
- **Độ chính xác:** ≥ 80% câu trả lời đúng và liên quan đến ngữ cảnh câu hỏi
- **Tính sẵn sàng:** Hoạt động 24/7; downtime ảnh hưởng đáng kể đến người dùng mới
- **Bảo mật:** 100% dữ liệu xử lý nội bộ — không có thông tin nào rời hạ tầng on-premise

### Measurable Outcomes

| Chỉ số | Hiện tại | Mục tiêu T3 | Mục tiêu T12 |
|--------|----------|-------------|--------------|
| Thời gian phản hồi support | > 10 phút | < 10 giây (auto) | < 10 giây (auto) |
| % câu hỏi tự động xử lý | 0% | 70% | 80% |
| Lượng câu hỏi/ngày (capacity) | — | ~100 | ~500+ |
| Độ chính xác câu trả lời | — | ≥ 80% | ≥ 80% |

## User Journeys

### Journey 1: Nhân viên mới — Tạo phiếu nhập sản xuất (Happy Path)

**Nhân vật:** Minh — nhân viên kho vừa vào làm tuần đầu tại bộ phận Sản xuất.

**Tình huống:** Minh nhận nhiệm vụ tạo phiếu nhập sản xuất nhưng chưa nắm quy trình. Trước đây anh sẽ nhắn tin lên nhóm Support và chờ — đôi khi cả buổi sáng.

**Hành trình với GreenSys:**
1. Minh mở Oracle APEX, thấy icon GreenSys ở góc màn hình, nhấn vào
2. Chọn module **Sản xuất** → chọn câu hỏi gợi ý *"Cách tạo phiếu nhập sản xuất?"*
3. GreenSys phản hồi trong < 10 giây, trình bày toàn bộ quy trình theo thứ tự:
   - **Bước 1:** Tạo định mức sản phẩm → `[Tạo định mức]`
   - **Bước 2:** Tạo đơn hàng bán → `[Tạo đơn hàng bán]`
   - **Bước 3:** Tạo kế hoạch sản xuất với đơn hàng bán → `[Tạo kế hoạch SX]`
   - **Bước 4:** Tạo kế hoạch sản xuất → `[Xem kế hoạch SX]`
   - **Bước 5:** Tạo lệnh sản xuất → `[Tạo lệnh SX]`
   - **Bước 6:** Tạo dự báo → `[Tạo dự báo]`
   - **Bước 7:** Ghi nhận lệnh sản xuất → `[Ghi nhận]`
   - **Bước 8:** Ghi nhận nhật ký sản xuất → `[Nhật ký SX]`
   - **Bước 9:** Tạo phiếu nhập sản xuất → `[Tạo phiếu nhập]`
4. Minh nhấn `[Tạo định mức]` → redirect thẳng đến trang tạo định mức sản phẩm
5. Minh hoàn thành từng bước, quay lại hỏi GreenSys khi cần giải thích thêm
6. **Kết quả:** Minh hoàn thành phiếu nhập sản xuất trong buổi sáng, không cần gọi Support

**Cảm xúc:** Lo lắng → Tự tin → Có thành tựu

---

### Journey 2: Nhân viên — Câu hỏi ngoài phạm vi DataLake (Edge Case)

**Nhân vật:** Lan — nhân viên kinh doanh, dùng hệ thống 6 tháng, gặp tình huống đặc thù.

**Tình huống:** Lan gặp lỗi hiển thị kỳ lạ trên báo cáo CRM, không thuộc tài liệu nào trong DataLake — đây là bug thực sự cần dev xử lý.

**Hành trình:**
1. Lan hỏi GreenSys: *"Báo cáo doanh số tháng này hiển thị sai số liệu, tại sao?"*
2. GreenSys tìm kiếm DataLake nhưng không có thông tin phù hợp
3. GreenSys phản hồi: *"Tôi không tìm thấy thông tin về vấn đề này. Đây có thể là lỗi kỹ thuật cần đội Support xem xét."*
4. GreenSys hiển thị: `[Tạo ticket Support]` với nội dung câu hỏi đã điền sẵn
5. Lan nhấn nút → ticket được tạo tự động → Support nhận thông báo
6. **Kết quả:** Lan không bị bỏ lơ; Support nhận thông tin đầy đủ để xử lý nhanh hơn

**Cảm xúc:** Bối rối → Được hỗ trợ → Yên tâm chờ đợi

---

### Journey 3: Admin/Dev — Cập nhật DataLake khi có quy trình mới

**Nhân vật:** Gia Huy — developer, người xây dựng và vận hành GreenSys.

**Tình huống:** Sau khi cập nhật quy trình xuất kho, Gia Huy cần GreenSys phản ánh đúng quy trình mới.

**Hành trình:**
1. Gia Huy soạn tài liệu hướng dẫn mới dưới dạng Markdown
2. Upload vào DataLake qua giao diện quản trị
3. Hệ thống xử lý và index tài liệu mới vào vector database
4. Gia Huy test: *"Quy trình xuất kho mới nhất là gì?"*
5. GreenSys trả lời đúng theo tài liệu vừa cập nhật
6. **Kết quả:** DataLake luôn phản ánh quy trình hiện hành — assistant không đưa thông tin lỗi thời

**Cảm xúc:** Chủ động → Kiểm soát được hệ thống → Tự tin về chất lượng dữ liệu

---

### Journey 4: Quản lý — Theo dõi báo cáo câu hỏi thường gặp

**Nhân vật:** Anh Tuấn — Trưởng phòng Sản xuất, muốn hiểu nhân viên đang gặp khó khăn ở đâu.

**Tình huống:** Cuối tháng, anh Tuấn xem nhân viên hay hỏi về vấn đề gì nhất để cải thiện tài liệu đào tạo.

**Hành trình:**
1. Anh Tuấn truy cập dashboard báo cáo GreenSys
2. Xem Top 10 câu hỏi thường gặp trong tháng theo module
3. Phát hiện: 30% câu hỏi liên quan "Tạo lệnh sản xuất" → bước này cần tài liệu hướng dẫn rõ hơn
4. Chuyển insight cho Gia Huy → cập nhật DataLake với tài liệu chi tiết hơn
5. **Kết quả:** Vòng lặp cải thiện liên tục — hệ thống ngày càng thông minh hơn

**Cảm xúc:** Tò mò → Có insight cụ thể → Ra quyết định cải thiện

---

### Journey Requirements Summary

| Hành trình | Tính năng cần thiết |
|-----------|-------------------|
| Nhân viên mới - Happy Path | Q&A engine, RAG pipeline, Action Buttons, redirect đến page APEX |
| Nhân viên - Edge Case | Phát hiện "không biết", tự động tạo ticket Support, form điền sẵn |
| Admin/Dev - DataLake | Giao diện upload tài liệu, vector indexing, test interface |
| Quản lý - Báo cáo | Dashboard thống kê câu hỏi, lọc theo module, xuất báo cáo |

## Domain-Specific Requirements

### Bảo mật & Xác thực

- GreenSys **tái sử dụng session đăng nhập Oracle APEX** hiện có — không yêu cầu đăng nhập riêng
- **Phân quyền câu hỏi theo vai trò:** Không áp dụng cho MVP — mọi người dùng đã đăng nhập đều có quyền truy cập như nhau. Tính năng này được lên kế hoạch cho Phase 3
- **Lịch sử hội thoại** lưu trữ theo từng người dùng (session-based + persistent) — người dùng xem lại câu hỏi và câu trả lời trước đó
- 100% dữ liệu xử lý và lưu trữ nội bộ — không có thông tin nào rời hạ tầng on-premise

### Tích hợp Oracle APEX

- GreenSys được nhúng dưới dạng **plugin native trong Oracle APEX 24.2** — floating widget hoặc panel cố định
- **Action Buttons** redirect người dùng đến đúng trang APEX tương ứng trong cùng session đang đăng nhập
- Tích hợp không làm gián đoạn luồng làm việc hiện tại trên APEX

### Kiến trúc DataLake

DataLake đóng **hai vai trò song song:**

**Vai trò 1 — Kho tài liệu hướng dẫn:**
- Lưu trữ tài liệu nghiệp vụ dưới dạng chuẩn **Markdown (.md)**
- Các định dạng khác (Word, PDF, Excel) cần convert sang Markdown trước khi nạp
- Tài liệu được vector-indexed phục vụ RAG pipeline

**Vai trò 2 — Tầng ETL & làm sạch dữ liệu Oracle DB:**
- Dữ liệu từ Oracle DB 19c được trích xuất, làm sạch và chuẩn hóa trong DataLake trước khi cung cấp cho assistant
- GreenSys truy vấn DataLake (không truy vấn trực tiếp Oracle DB) để đảm bảo tốc độ và độ chính xác

### Ràng buộc Kỹ thuật

- **Hạ tầng:** On-premise server, CPU-only (không có GPU)
- **LLM:** Ollama + Qwen2.5 7B (GGUF Q4_K_M) — tối ưu cho CPU
- **Vector Database:** ChromaDB hoặc Qdrant (phù hợp CPU-only)
- **Định dạng tài liệu chuẩn:** Markdown — tất cả tài liệu đầu vào phải chuẩn hóa trước khi nạp
- **RAM tối thiểu server:** 16GB để chạy ổn định Qwen2.5 7B Q4_K_M

## Innovation & Novel Patterns

### Detected Innovation Areas

**Innovation 1 — AI Agent hành động được trong ERP**
Hầu hết chatbot doanh nghiệp chỉ trả lời câu hỏi. GreenSys kết hợp Q&A với **Action Buttons có ngữ cảnh** — assistant hiểu người dùng đang hỏi về quy trình nào và gợi ý đúng nút thao tác, redirect thẳng vào đúng trang APEX. Đây là bước tiến từ "chatbot thụ động" sang "AI agent chủ động hỗ trợ hành động" trong môi trường ERP.

**Innovation 2 — DataLake đóng vai trò kép (ETL + Knowledge Base)**
Thông thường RAG systems chỉ dùng DataLake để lưu tài liệu. GreenSys dùng DataLake đồng thời làm tầng ETL làm sạch dữ liệu Oracle DB — kiến trúc thực dụng và hiệu quả cho môi trường ERP phức tạp với dữ liệu chưa sạch.

**Innovation 3 — Local LLM bảo mật hoàn toàn trong hệ thống ERP**
Thay vì dùng API cloud (OpenAI, Oracle ODA...), GreenSys chọn mô hình on-premise CPU-only — giải quyết bài toán bảo mật dữ liệu doanh nghiệp với chi phí vận hành tối thiểu. Hướng đi phù hợp cho SME không đủ ngân sách cho giải pháp cloud enterprise.

### Market Context & Competitive Landscape

| Giải pháp | Hạn chế | GreenSys |
|-----------|---------|---------|
| Oracle ODA | Chi phí cao, phụ thuộc cloud Oracle | ✓ Chi phí thấp, on-premise |
| ChatGPT API / Gemini | Dữ liệu rời hạ tầng nội bộ | ✓ 100% nội bộ |
| Tự xây custom chatbot | Thiếu tích hợp ERP sâu | ✓ Tích hợp native APEX |

### Validation Approach

- **Phase 1 Pilot:** Triển khai cho 10–20 người dùng module Sản xuất, đo tỷ lệ câu hỏi tự động giải quyết
- **Accuracy Test:** Bộ 50 câu hỏi mẫu từ lịch sử support thực tế, kiểm tra độ chính xác ≥ 80%
- **Performance Test:** Đo thời gian phản hồi trên server CPU-only với tải thực tế

### Innovation Risk Mitigation

| Rủi ro Innovation | Fallback |
|------------------|---------|
| Qwen2.5 7B không đủ mạnh cho tiếng Việt | Thử Llama 3.1 8B hoặc tăng lên 14B nếu RAM đủ |
| Action Buttons khó tích hợp với APEX 24.2 | Dùng URL redirect đơn giản thay vì deep integration |
| DataLake ETL quá phức tạp để duy trì | Bắt đầu chỉ với tài liệu hướng dẫn, thêm Oracle DB data ở Phase 2 |

## Web App / Enterprise Plugin — Specific Requirements

### Project-Type Overview

GreenSys là **floating widget plugin** nhúng vào Oracle APEX 24.2, hoạt động theo mô hình **Pure Guided Conversation** (không có free-text input) lấy cảm hứng từ Oracle Digital Assistant (ODA). Người dùng chỉ tương tác bằng cách chọn option được gợi ý — đảm bảo kiểm soát 100% chất lượng phản hồi.

### Technical Architecture Considerations

**Conversation Flow Architecture:**

```
[Floating Button] → [Mở Widget]
        ↓
[Menu danh mục]
  Sản xuất  |  CRM
        ↓ (chọn module)
[Danh sách câu hỏi thường gặp]
  • Câu hỏi 1
  • Câu hỏi 2
  • Câu hỏi 3
  Tạo ticket Support
        ↓ (chọn câu hỏi)
[Câu trả lời + Action Buttons + Gợi ý tiếp theo]
  Nội dung trả lời...
  [Action Button 1] [Action Button 2]
  Bạn có muốn biết thêm:
    • Câu hỏi liên quan 1
    • Câu hỏi liên quan 2
  Tạo ticket Support   (luôn hiển thị)
```

### UI/UX Requirements

| Thuộc tính | Quyết định |
|-----------|-----------|
| **Widget style** | Floating button góc màn hình (Zalo/Messenger style) |
| **Interaction model** | Pure Guided Conversation — chỉ suggestion chips, không free-text input |
| **Input mode** | Không có ô nhập văn bản — người dùng chỉ nhấn nút |
| **Phản hồi dạng** | Structured message: text + action buttons + suggestion chips |
| **Fallback cố định** | Option "Tạo ticket Support" luôn hiển thị ở cuối mỗi màn hình |
| **Browser support** | Cross-browser (Chrome, Edge, Firefox, Safari) + Cross-OS |
| **Mobile** | Không áp dụng cho MVP — desktop only |

### Conversation Content Requirements

- **Thư viện câu hỏi** xây dựng và duy trì theo từng module (Sản xuất, CRM)
- Mỗi câu hỏi có: nội dung câu trả lời + danh sách action buttons + danh sách câu hỏi gợi ý tiếp theo
- RAG pipeline dùng để **tạo và cập nhật nội dung câu trả lời** từ DataLake — không xử lý free-text từ người dùng
- Cấu trúc conversation tree phải được thiết kế trước khi deploy

### Integration Requirements

| Tích hợp | Mô tả |
|---------|-------|
| **Oracle APEX 24.2** | Plugin native, tái sử dụng session đăng nhập hiện có |
| **Action Buttons** | Redirect URL đến đúng trang APEX trong cùng session |
| **Ticket Support** | Tạo ticket tự động với thông tin câu hỏi điền sẵn |
| **Oracle DB 19c** | Truy vấn qua DataLake (không truy vấn trực tiếp) |

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Experience MVP — người dùng cảm nhận được giá trị thực (AI trả lời đúng, action buttons hoạt động) ngay từ ngày đầu ra mắt

**Nguồn lực:** Solo developer (Gia Huy) — scope mỗi phase được thiết kế để một người có thể hoàn thành

**Nguyên tắc:** Bắt đầu với 2 module có dữ liệu rõ nhất (Sản xuất + CRM), validate hệ thống AI hoạt động ổn định, rồi mới mở rộng

### Phase 1 — MVP: Core AI Assistant

**Mục tiêu:** Người dùng hỏi, AI trả lời đúng trong < 10 giây về quy trình Sản xuất + CRM

**Must-Have:**
- Floating widget plugin trong Oracle APEX 24.2
- Guided conversation flow (ODA-style — chỉ suggestion chips, không free-text)
- DataLake với tài liệu hướng dẫn Sản xuất + CRM (định dạng Markdown)
- RAG pipeline: Ollama + Qwen2.5 7B Q4_K_M + ChromaDB
- Câu trả lời sinh ra từ DataLake qua RAG
- Action Buttons redirect đến đúng trang APEX
- Fallback "Tạo ticket Support" tự động (luôn hiển thị)
- Lưu lịch sử hội thoại theo user
- Cross-browser (Chrome, Edge, Firefox, Safari)

**Không có trong Phase 1:**
- Truy vấn dữ liệu thực từ Oracle DB (chỉ dùng tài liệu hướng dẫn)
- Admin tool quản lý câu hỏi
- Dashboard analytics cho Quản lý
- Phân quyền theo vai trò

### Phase 2 — AI Enhancement: DataLake ETL + Admin

**Mục tiêu:** Hệ thống tự trả lời câu hỏi về dữ liệu thực tế + dễ maintain hơn

**Bao gồm:**
- ETL pipeline trích xuất & làm sạch dữ liệu Oracle DB 19c vào DataLake
- Trả lời câu hỏi dữ liệu thực: *"Đơn hàng #123 đang ở trạng thái nào?"*
- Tool quản trị: admin thêm/sửa/xóa câu hỏi không cần deploy lại
- Dashboard câu hỏi thường gặp cho Quản lý (Top 10/tháng theo module)

### Phase 3 — Expansion: Mở rộng toàn hệ thống

**Mục tiêu:** GreenSys phủ toàn bộ Oracle APEX ERP

**Bao gồm:**
- Mở rộng sang: Xây dựng, Bán hàng, Kế toán, Nhân sự
- Phân quyền câu hỏi theo vai trò người dùng
- Tối ưu hiệu suất dựa trên dữ liệu sử dụng thực tế
- Mobile support (nếu cần)

### Risk Mitigation Strategy

| Loại rủi ro | Rủi ro cụ thể | Mức độ | Giảm thiểu |
|------------|--------------|--------|-----------|
| **Kỹ thuật** | Tốc độ phản hồi > 10s (CPU-only) | Trung bình | Qwen2.5 7B Q4_K_M + tối ưu RAG chunk size, giới hạn context window |
| **Kỹ thuật** | Plugin APEX xung đột với phiên bản 24.2 | Thấp | Test kỹ trước deploy, theo dõi Oracle APEX release notes |
| **Nội dung** | Dữ liệu DataLake không sạch → câu trả lời sai | Cao | Quy trình ETL chặt chẽ, review dữ liệu trước khi index |
| **Nội dung** | Tài liệu lỗi thời → assistant đưa thông tin cũ | Trung bình | Quy trình cập nhật DataLake định kỳ khi có thay đổi quy trình |
| **Nội dung** | Tài liệu chưa đủ → câu trả lời thiếu | Trung bình | Ưu tiên document hóa Sản xuất + CRM trước khi launch |
| **Nguồn lực** | Solo dev — scope Phase 1 quá lớn | Trung bình | Nếu cần, tạm hoãn lịch sử hội thoại sang Phase 2 |
| **Adoption** | Người dùng không quen guided flow | Thấp | Onboarding ngắn khi lần đầu mở widget |

## Functional Requirements

### 1. Giao diện Widget (Conversation Interface)

- **FR1:** Người dùng có thể mở/đóng GreenSys assistant từ floating button cố định trên giao diện APEX
- **FR2:** Người dùng có thể chọn module (Sản xuất, CRM) từ menu danh mục khi mở widget
- **FR3:** Người dùng có thể xem danh sách câu hỏi gợi ý theo module đã chọn
- **FR4:** Người dùng có thể chọn câu hỏi từ danh sách gợi ý để nhận câu trả lời
- **FR5:** Người dùng có thể xem câu hỏi gợi ý tiếp theo liên quan sau khi nhận câu trả lời
- **FR6:** Người dùng có thể quay về menu danh mục từ bất kỳ màn hình nào

### 2. Knowledge & AI Engine

- **FR7:** Hệ thống sinh câu trả lời từ DataLake dựa trên câu hỏi được chọn qua RAG pipeline
- **FR8:** Hệ thống tìm kiếm thông tin liên quan trong DataLake và trả về nội dung phù hợp nhất
- **FR9:** Hệ thống trả lời câu hỏi về quy trình nghiệp vụ module Sản xuất
- **FR10:** Hệ thống trả lời câu hỏi về quy trình nghiệp vụ module CRM
- **FR11:** *(Phase 2)* Hệ thống truy vấn và trả lời câu hỏi dựa trên dữ liệu thực tế từ Oracle DB

### 3. Action Integration (APEX Navigation)

- **FR12:** Hệ thống hiển thị Action Buttons phù hợp với nội dung câu trả lời
- **FR13:** Người dùng có thể nhấn Action Button để được điều hướng đến đúng trang APEX tương ứng
- **FR14:** Action Buttons điều hướng trong cùng session đăng nhập hiện tại của người dùng

### 4. Support Escalation

- **FR15:** Hệ thống luôn hiển thị option "Tạo ticket Support" ở cuối mỗi màn hình câu trả lời
- **FR16:** Người dùng có thể tạo ticket Support với nội dung câu hỏi được điền sẵn tự động
- **FR17:** Hệ thống nhận diện khi không tìm được câu trả lời phù hợp và tự động gợi ý tạo ticket

### 5. User Session & History

- **FR18:** Hệ thống tái sử dụng session đăng nhập Oracle APEX hiện có — không yêu cầu đăng nhập riêng
- **FR19:** Người dùng có thể xem lại lịch sử hội thoại của mình với assistant
- **FR20:** Hệ thống lưu trữ lịch sử hội thoại riêng biệt theo từng người dùng

### 6. DataLake & Content Management

- **FR21:** Admin có thể upload tài liệu hướng dẫn (định dạng Markdown) vào DataLake
- **FR22:** Hệ thống xử lý và index tài liệu vào vector database sau khi upload
- **FR23:** Admin có thể test câu trả lời của assistant sau khi cập nhật tài liệu
- **FR24:** *(Phase 2)* Admin có thể thêm/sửa/xóa câu hỏi trong thư viện mà không cần deploy lại
- **FR25:** *(Phase 2)* Hệ thống trích xuất và làm sạch dữ liệu từ Oracle DB 19c vào DataLake

### 7. Analytics & Reporting

- **FR26:** *(Phase 2)* Quản lý có thể xem dashboard câu hỏi thường gặp theo module
- **FR27:** *(Phase 2)* Quản lý có thể lọc báo cáo theo khoảng thời gian và module
- **FR28:** *(Phase 2)* Hệ thống thống kê tỷ lệ câu hỏi tự động giải quyết vs. escalate to Support

### 8. Module Expansion

- **FR29:** *(Phase 3)* Hệ thống hỗ trợ câu hỏi về module Xây dựng
- **FR30:** *(Phase 3)* Hệ thống hỗ trợ câu hỏi về module Bán hàng
- **FR31:** *(Phase 3)* Hệ thống hỗ trợ câu hỏi về module Kế toán
- **FR32:** *(Phase 3)* Hệ thống hỗ trợ câu hỏi về module Nhân sự
- **FR33:** *(Phase 3)* Admin có thể cấu hình phân quyền câu hỏi theo vai trò người dùng

## Non-Functional Requirements

### Performance

- **NFR1:** Hệ thống trả về câu trả lời trong **< 10 giây** kể từ khi người dùng chọn câu hỏi, đo trên server CPU-only với tải thông thường
- **NFR2:** Widget tải và hiển thị trong **< 2 giây** sau khi người dùng nhấn floating button
- **NFR3:** Hệ thống xử lý đồng thời tối thiểu **10 phiên hội thoại** mà không làm giảm tốc độ phản hồi quá 20%
- **NFR4:** Độ chính xác câu trả lời đạt **≥ 80%** đo trên bộ câu hỏi kiểm thử chuẩn từ lịch sử support thực tế

### Security & Privacy

- **NFR5:** 100% dữ liệu hội thoại, tài liệu DataLake và model AI lưu trữ và xử lý **hoàn toàn on-premise** — không có bất kỳ dữ liệu nào gửi ra ngoài hạ tầng nội bộ
- **NFR6:** GreenSys tái sử dụng **cơ chế xác thực hiện có của Oracle APEX** — không tạo điểm xác thực độc lập
- **NFR7:** Lịch sử hội thoại của mỗi người dùng **chỉ hiển thị cho chính người dùng đó** — không có truy cập chéo giữa tài khoản
- **NFR8:** Hệ thống không lưu trữ thông tin nhạy cảm (mật khẩu, token) trong lịch sử hội thoại

### Reliability & Availability

- **NFR9:** Hệ thống đạt **uptime 24/7** trong giờ vận hành bình thường; bảo trì thực hiện ngoài giờ làm việc
- **NFR10:** Khi RAG pipeline hoặc LLM gặp lỗi, hệ thống **hiển thị thông báo lỗi rõ ràng** và luôn cho phép người dùng tạo ticket Support — không treo màn hình
- **NFR11:** DataLake có **cơ chế backup** định kỳ để tránh mất tài liệu đã index

### Integration

- **NFR12:** Plugin tương thích với **Oracle APEX 24.2** và không gây xung đột với các component APEX hiện có
- **NFR13:** Widget hoạt động ổn định trên **Chrome, Edge, Firefox, Safari** phiên bản 2 năm gần nhất trên Windows và macOS
- **NFR14:** Action Buttons redirect đúng trang APEX **trong cùng tab trình duyệt** mà không tạo tab mới hoặc làm mất session
- **NFR15:** Tích hợp tạo ticket Support hoàn thành trong **< 3 giây** kể từ khi người dùng nhấn nút

### Scalability

- **NFR16:** Hệ thống xử lý ổn định tối thiểu **500 câu hỏi/ngày** mà không suy giảm hiệu suất
- **NFR17:** Hệ thống hỗ trợ **20 phiên hội thoại đồng thời** trong giờ cao điểm mà thời gian phản hồi vẫn < 10 giây
- **NFR18:** Kiến trúc DataLake có khả năng mở rộng khi bổ sung tài liệu module mới (Phase 3) mà không cần rebuild toàn bộ vector index
