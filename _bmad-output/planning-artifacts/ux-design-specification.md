---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
status: complete
completedAt: '2026-05-05'
inputDocuments:
  - "_bmad-output/planning-artifacts/prd.md"
workflowType: 'ux-design'
projectName: 'GreenSys'
---

# UX Design Specification — GreenSys

**Author:** Gia Huy
**Date:** 2026-05-05

---

<!-- UX design content will be appended sequentially through collaborative workflow steps -->

## Executive Summary

### Project Vision

GreenSys Digital Assistant là trợ lý AI nội bộ nhúng vào Oracle APEX 24.2 dưới dạng floating widget. Mục tiêu UX: nhân viên nội bộ tự giải quyết vướng mắc nghiệp vụ ngay trong APEX — không rời workflow, không chờ Support — thông qua Q&A engine + Action Buttons dẫn thẳng đến trang tương ứng.

### Target Users

**Nhân viên nội bộ (người dùng chính):** Đặc biệt người mới, chưa thành thạo quy trình Sản xuất và CRM. Cần hướng dẫn từng bước + Action Buttons để thực hiện ngay.

**Admin/Dev:** Quản lý DataLake — upload tài liệu, test responses, theo dõi chất lượng hệ thống.

**Quản lý:** Xem dashboard báo cáo câu hỏi thường gặp để ra quyết định cải thiện.

### Key Design Challenges

1. **Non-intrusive embedding**: Widget không che khuất nội dung APEX, dễ thu gọn/mở rộng
2. **Action Button trust**: Người dùng phải tin và sẵn sàng bấm để redirect đến đúng trang
3. **Latency expectation management**: Loading indicator rõ ràng trong 10s xử lý CPU-only
4. **Zero-friction discoverability**: Người dùng mới phát hiện và sử dụng widget ngay

### Design Opportunities

1. **Quick-pick suggested questions** theo module hiện tại → zero typing, mọi người dùng đều bắt đầu được
2. **Inline contextual Action Buttons** theo từng bước quy trình → giảm cognitive load
3. **Progressive disclosure UI** → widget nhỏ gọn mặc định, mở rộng khi cần

## Core User Experience

### Defining Experience

GreenSys là **guided assistant**, không phải conversational chatbot. Người dùng điều hướng bằng cách chọn từ danh sách câu hỏi được thiết kế sẵn — không gõ tự do. Trải nghiệm cốt lõi là vòng lặp 3 bước:

1. **Chọn** — Mở widget → chọn module → chọn câu hỏi gợi ý
2. **Đọc** — Nhận response có cấu trúc: hướng dẫn từng bước + Action Buttons inline
3. **Hành động** — Bấm Action Button → trang APEX đúng mở trong tab mới

### Platform Strategy

- **Platform**: Desktop-first, Oracle APEX 24.2, browser-based
- **Resolution mục tiêu**: 1920×1080 (primary)
- **Input**: Mouse + keyboard; không có yêu cầu touch/mobile
- **Widget type**: Floating button cố định góc màn hình — toggle open/close bằng 1 click
- **Action Button behavior**: Mở tab mới trong cùng browser session APEX
- **Chat history**: Không hiển thị cho người dùng cuối — chỉ dev/admin truy cập

### Effortless Interactions

Những thao tác phải hoàn toàn không cần suy nghĩ:

- **Zero typing**: Toàn bộ interaction bằng click — chọn module, chọn câu hỏi, bấm button
- **Module-scoped questions**: Chỉ hiển thị câu hỏi liên quan đến module đang làm
- **Widget toggle**: 1 click mở, 1 click đóng — không che khuất nội dung APEX
- **Auto-fill ticket**: Khi escalate Support, nội dung câu hỏi điền sẵn — không nhập tay
- **Action Button clarity**: Label button = tên trang đích trong APEX — không mơ hồ

### Critical Success Moments

| Khoảnh khắc | Mô tả | Chỉ số thành công |
|-------------|-------|------------------|
| **Discovery** | Người dùng mới mở widget lần đầu → thấy ngay câu hỏi liên quan | < 3 giây để tìm thấy câu hỏi cần |
| **Response** | Câu trả lời xuất hiện với các bước rõ ràng + Action Buttons | < 10 giây, không cần đọc lại |
| **Action** | Bấm button → đúng trang APEX, đúng context | 100% redirect chính xác |
| **Completion** | Người dùng hoàn thành thao tác không cần gọi Support | Cảm giác "tôi tự làm được" |

### Experience Principles

1. **Guided, not open-ended**: Danh sách câu hỏi có chủ ý — chất lượng ổn định hơn tự do gõ
2. **Action over explanation**: Mỗi response phải enable hành động, không chỉ giải thích
3. **In-context, non-intrusive**: Widget sống trong APEX mà không cản trở workflow
4. **Trust through predictability**: Action Buttons luôn dẫn đến đúng chỗ — không bất ngờ
5. **Speed as respect**: < 10 giây là cam kết với thời gian người dùng

## Desired Emotional Response

### Primary Emotional Goals

**Mục tiêu cảm xúc #1 — Yên tâm:** Người dùng luôn cảm thấy được hỗ trợ, kể cả khi GreenSys không có câu trả lời. Không có "ngõ cụt" — mọi tình huống đều có hướng giải quyết.

**Mục tiêu cảm xúc #2 — Tin tưởng:** GreenSys là công cụ chuyên nghiệp, đáng tin cậy. Người dùng không cần kiểm chứng lại câu trả lời với đồng nghiệp.

**Mục tiêu cảm xúc #3 — Tự tin:** Sau khi dùng GreenSys, người dùng tự mình thực hiện được thao tác — không phụ thuộc vào Support.

### Emotional Journey Mapping

| Giai đoạn | Cảm xúc mục tiêu | Thiết kế hỗ trợ |
|-----------|------------------|-----------------|
| Mở widget lần đầu | Tò mò → Dễ tiếp cận | Câu hỏi gợi ý hiển thị ngay, không cần tìm |
| Chọn câu hỏi | Tập trung | Danh sách câu hỏi rõ ràng, có phân nhóm |
| Đang chờ response | Bình tĩnh, được cập nhật | Progress indicator hiển thị trạng thái xử lý |
| Đọc response (happy path) | Tự tin, có định hướng | Response cấu trúc rõ, từng bước, Action Buttons nổi bật |
| Edge case — không có câu trả lời | Được hỗ trợ → Yên tâm | Thông báo trung thực + tự động tạo ticket Support |
| Sau khi hoàn thành | Có thành tựu | Đã tự xử lý được mà không cần gọi Support |
| Quay lại lần sau | Quen thuộc → Hiệu quả | Widget ở đúng chỗ cũ, quy trình đã biết |

### Micro-Emotions

**Ưu tiên xây dựng:**
- **Tin tưởng** (vs Nghi ngờ): Đây là micro-emotion quan trọng nhất — response phải có cấu trúc, chính xác, professional
- **Bình tĩnh** (vs Lo lắng): Loading state phải transparent — người dùng biết hệ thống đang làm gì
- **Được hỗ trợ** (vs Bị bỏ lại): Edge cases không được là ngõ cụt

**Cảm xúc cần tránh tuyệt đối:**
- **Nghi ngờ**: Câu trả lời mơ hồ, thiếu cấu trúc, hoặc mâu thuẫn với thực tế APEX
- **Tức giận**: Chờ đợi không có phản hồi, redirect sai trang, câu hỏi không thể tìm thấy

### Design Implications

| Cảm xúc mục tiêu | Quyết định thiết kế |
|------------------|---------------------|
| **Tin tưởng** | Tone chuyên nghiệp, ngắn gọn; response có cấu trúc rõ (numbered steps); không dùng ngôn ngữ không chắc chắn |
| **Bình tĩnh khi chờ** | Progress indicator với text trạng thái ("Đang tìm kiếm...", "Đang xử lý...") — không chỉ spinner |
| **Được hỗ trợ (edge case)** | Thông báo "Tôi không tìm thấy thông tin về vấn đề này" + nút `[Tạo ticket Support]` luôn hiển thị |
| **Tránh nghi ngờ** | Action Buttons label = tên trang APEX chính xác; không dùng label mơ hồ ("Xem thêm", "Click here") |
| **Tránh tức giận** | Không bao giờ để loading > 10s mà không có feedback; redirect luôn đúng trang |

### Emotional Design Principles

1. **No dead ends**: Mọi tình huống — kể cả "không biết" — đều có hướng tiếp theo rõ ràng
2. **Transparency builds trust**: Hiển thị trạng thái xử lý, không ẩn thông tin về giới hạn
3. **Professional, not friendly**: Tone nghiêm túc, cấu trúc rõ ràng — công cụ đáng tin, không phải chatbot dễ thương
4. **Precision prevents doubt**: Label chính xác, bước rõ ràng, không mơ hồ

## UX Pattern Analysis & Inspiration

### Inspiring Products Analysis

**Oracle Digital Assistant (oracle.com/cloud)**

Oracle's own website chatbot là inspiration trực tiếp và toàn diện cho GreenSys — cả về chức năng lẫn giao diện. Đây là phân tích chi tiết:

| Yếu tố UX | Oracle Chatbot | Áp dụng cho GreenSys |
|-----------|----------------|----------------------|
| **Vị trí** | Floating button góc dưới-phải | Giống — floating button cố định góc dưới-phải trong APEX |
| **Trigger button** | Icon chat tròn, màu Oracle Red (#C74634) | Tương tự — icon + label ngắn (vd: "GreenSys") |
| **Panel** | Slide up từ dưới, ~360-400px rộng | Giống — panel chiều cao đủ hiển thị câu trả lời dài |
| **Header** | Tối màu, branding, nút đóng/thu nhỏ | Giống — header với tên "GreenSys", nút minimize |
| **Interaction model** | Quick-reply buttons — chọn, không gõ | Giống hoàn toàn — GreenSys không có free text input |
| **Response format** | Structured text + card layout | Giống — numbered steps + Action Buttons inline |
| **Loading state** | Typing indicator (animated dots) | Mở rộng — typing dots + text trạng thái ("Đang xử lý...") |
| **Tone** | Professional, enterprise-grade | Giống — không playful, ngôn ngữ chuyên nghiệp |

### Transferable UX Patterns

**Navigation Patterns:**
- **Floating widget toggle**: 1 click mở panel, 1 click đóng — không chiếm không gian APEX khi thu gọn
- **Category-first navigation**: Hiển thị danh mục module (Sản xuất / CRM) trước khi hiển thị câu hỏi — giảm cognitive load, người dùng tìm đúng nhanh hơn

**Interaction Patterns:**
- **Quick-reply button rows**: Câu hỏi gợi ý hiển thị dưới dạng button có thể bấm — loại bỏ hoàn toàn việc gõ, phù hợp cho người dùng mọi trình độ
- **Inline action cards**: Action Buttons được nhúng trực tiếp vào response, không phải menu riêng — người dùng thấy hành động ngay tại ngữ cảnh
- **Graceful failure flow**: Khi không có câu trả lời, hiển thị thông báo rõ ràng + button escalate — không bao giờ dead end

**Visual Patterns:**
- **Dark header + light body**: Tạo sự phân tách rõ ràng giữa branding và nội dung
- **Typing indicator**: Animated dots trong khi xử lý — báo hiệu "hệ thống đang làm việc", giảm lo lắng
- **Card-style structured responses**: Mỗi bước là một unit rõ ràng — dễ scan, dễ theo

### Anti-Patterns to Avoid

1. **Free text input as primary interaction**: Người dùng gõ tùy ý → LLM trả lời không kiểm soát được → mất trust. GreenSys chọn guided questions thay thế.
2. **Full-screen takeover**: Widget mở toàn màn hình → gián đoạn workflow APEX. Giữ panel nhỏ gọn, có thể thu nhỏ bất cứ lúc nào.
3. **Generic loading spinner không text**: Spinner đơn lẻ không cho biết hệ thống đang làm gì → người dùng không chắc có bị đứng không. Luôn kèm text trạng thái.
4. **Ambiguous action button labels**: Nút "Xem thêm", "Click here" không cho biết đích đến → người dùng ngại bấm. Luôn dùng tên trang APEX chính xác.
5. **Conversation history cho end-user**: Lịch sử hội thoại hiển thị cho người dùng cuối tạo clutter và câu hỏi về privacy. GreenSys giữ history chỉ cho dev/admin.

### Design Inspiration Strategy

**Adopt — áp dụng trực tiếp:**
- Floating button góc dưới-phải, circular, với accent color
- Dark header panel + light content area
- Quick-reply buttons làm primary interaction
- Typing indicator + text trạng thái trong loading state
- Professional tone, structured responses

**Adapt — áp dụng có điều chỉnh:**
- Oracle dùng Oracle Red → GreenSys dùng màu phù hợp với branding APEX của GreenSys (cần xác nhận ở bước Design System)
- Oracle panel ~360px → GreenSys có thể cần rộng hơn (~400-440px) để hiển thị Action Buttons multi-step rõ ràng
- Oracle loading = typing dots → GreenSys thêm text ("Đang tìm kiếm tài liệu...", "Đang xử lý...") vì response time lên đến 10s

**Avoid — không áp dụng:**
- Free text input
- Full-screen mode
- Conversation history visible to end-users

## Design System Foundation

### Design System Choice

**Lựa chọn: Custom CSS — APEX Universal Theme Integration**

GreenSys widget được xây dựng hoàn toàn bằng custom CSS thuần, kế thừa và mở rộng CSS variables của Oracle APEX Universal Theme. Không dùng framework UI bên ngoài.

### Rationale for Selection

1. **Zero conflict**: Custom CSS không xung đột với APEX Universal Theme, jQuery, hay Oracle JET đã được load sẵn trong môi trường APEX
2. **Native blend**: Widget trông như một phần của APEX — không phải công cụ bên ngoài cắm vào
3. **Solo dev friendly**: Một developer có thể kiểm soát hoàn toàn mà không cần học framework mới
4. **Lightweight**: Không thêm bundle size hay dependency — plugin nhỏ gọn, load nhanh
5. **Brand flexibility**: CSS variables dễ override khi brand color được xác định

### Implementation Approach

**Kế thừa từ APEX Universal Theme:**
- Dùng APEX CSS variables (`--a-color-*`, `--a-spacing-*`, `--a-font-*`) làm nền tảng
- Widget tự động thích ứng khi theme APEX thay đổi (dark/light mode nếu có)
- Typography kế thừa font-family của APEX (`font-family: var(--a-font-body)`)

**Cấu trúc CSS của plugin:**
```
greensys-widget.css
├── :root overrides     (brand color tokens — placeholder, fill sau)
├── .gs-widget-trigger  (floating button)
├── .gs-widget-panel    (chat panel container)
├── .gs-panel-header    (dark header)
├── .gs-question-list   (quick-reply buttons)
├── .gs-response-body   (response content area)
├── .gs-action-buttons  (inline Action Buttons)
└── .gs-loading-state   (progress indicator)
```

**Màu sắc (placeholder — sẽ override bằng brand color):**
- Accent color: kế thừa `--a-color-brand` của APEX (Oracle Red mặc định)
- Header background: `--a-color-neutral-10` (dark neutral)
- Panel background: `#FFFFFF`
- Text: `--a-color-text` của APEX

### Customization Strategy

- **Phase hiện tại**: Dùng APEX default colors → widget hòa vào theme hiện tại
- **Sau khi có brand color**: Override CSS variables ở `:root` trong plugin CSS — không cần sửa component styles
- **Responsive**: Design cho 1920×1080 primary; widget panel fixed-width (~400px), không cần breakpoints phức tạp
- **Isolation**: Widget CSS dùng prefix `.gs-` cho tất cả class → không ảnh hưởng CSS của APEX pages xung quanh

## 2. Core User Experience

### 2.1 Defining Experience

**"Select → Get Guided → Act"**

GreenSys có một defining experience: người dùng **chọn câu hỏi** từ danh sách gợi ý, **nhận hướng dẫn từng bước** ngay lập tức, rồi **bấm Action Button** để thực hiện thao tác trong APEX — tất cả trong cùng một flow, không cần rời khỏi trang đang làm.

Nếu Oracle Digital Assistant là "Ask → Get Answer", thì GreenSys là "Select → Get Guided → Act": bước **Act** thông qua Action Buttons là điểm khác biệt cốt lõi, biến trả lời thành hành động.

### 2.2 User Mental Model

**Trước GreenSys — Mental model hiện tại:**
> "Mình gặp vướng mắc → cần người giúp → nhắn Support → chờ"

Người dùng coi bản thân là người thụ động cần được cứu. Hệ thống APEX phức tạp củng cố tâm lý này — đặc biệt với người mới.

**Với GreenSys — Mental model mới:**
> "Mình gặp vướng mắc → tra GreenSys → tự làm được"

GreenSys chuyển người dùng từ thụ động sang chủ động. Mỗi lần tự xử lý thành công củng cố mental model mới này.

**Điểm dễ nhầm lẫn cần thiết kế cho:**
- Người dùng chưa biết widget có ở đó → cần trigger button dễ thấy
- Không chắc câu hỏi mình cần có trong danh sách không → cần phân nhóm rõ ràng
- Nghi ngờ Action Button có dẫn đúng chỗ không → label phải là tên trang APEX chính xác

### 2.3 Success Criteria

Defining experience coi là **thành công** khi:

| Tiêu chí | Ngưỡng |
|----------|--------|
| Người dùng tìm được câu hỏi cần | < 3 giây sau khi mở widget |
| Response xuất hiện với hướng dẫn rõ ràng | < 10 giây sau khi chọn câu hỏi |
| Người dùng nhấn Action Button ngay lần đầu | Không cần đọc lại, không do dự |
| Tab APEX mở đúng trang, đúng context | 100% chính xác |
| Người dùng hoàn thành thao tác không cần gọi Support | Kết quả cuối cùng |

### 2.4 Novel UX Patterns

**Pattern nền tảng — Established (quen thuộc với người dùng):**
- Floating chat widget → Oracle Digital Assistant, Intercom, Freshdesk đã phổ biến
- Quick-reply buttons → người dùng đã quen với giao diện chọn option thay vì gõ
- Typing indicator → chuẩn mực của mọi chat interface

**Novel twist — Điểm sáng tạo của GreenSys:**
- **Action Buttons inline trong response**: Không phải menu riêng, không phải link văn bản — là button có tên trang APEX chính xác, nhúng trong từng bước của hướng dẫn
- **Guided → Act trong một flow**: Người dùng không cần copy thông tin rồi tự tìm trang — widget và APEX hoạt động liền mạch qua tab mới
- **Graceful escalation**: Khi không biết → tự điền sẵn ticket Support — không để người dùng phải bắt đầu từ đầu

**Không cần user education**: Novel patterns được đặt trong familiar container (chat widget) → người dùng hiểu ngay mà không cần tutorial.

### 2.5 Experience Mechanics

**1. Initiation — Mở widget:**
- Trigger: Floating button `.gs-widget-trigger` góc dưới-phải, luôn visible
- Click → panel `.gs-widget-panel` slide up từ dưới (~300ms animation)
- Header hiển thị "GreenSys" + nút minimize (×)
- Default state: Hiển thị danh sách module (Sản xuất / CRM / ...)

**2. Interaction — Chọn và nhận response:**
- Chọn module → danh sách câu hỏi gợi ý của module đó hiển thị
- Click câu hỏi → loading state kích hoạt ngay lập tức
- Loading: Typing indicator (animated dots) + text luân phiên: "Đang tìm kiếm tài liệu..." → "Đang xử lý..." (tối đa 10s)
- Response render: Markdown → HTML, numbered steps, Action Buttons inline

**3. Feedback — Trong suốt quá trình:**
- Loading: Text trạng thái thay đổi mỗi 3s → người dùng biết hệ thống đang hoạt động
- Response: Cấu trúc rõ ràng → người dùng biết mình đang ở đâu trong quy trình
- Action Button hover: Visual feedback (color change) → rõ đây là nút có thể bấm
- Edge case: Thông báo "Không tìm thấy thông tin" + nút `[Tạo ticket Support]`

**4. Completion — Sau khi hành động:**
- Action Button click → tab mới mở đúng trang APEX
- Widget vẫn mở ở tab gốc → người dùng có thể hỏi tiếp câu hỏi tiếp theo
- Nút "Hỏi câu khác" hoặc "Về danh sách" → quay lại module selection

## Visual Design Foundation

### Color System

**Strategy**: Kế thừa APEX Universal Theme CSS variables làm nền tảng. Brand color override sẽ được áp dụng sau bằng cách thay thế các placeholder token trong `:root`.

**Semantic Color Tokens:**

| Token | APEX Variable (Placeholder) | Giá trị mặc định | Vai trò |
|-------|---------------------------|------------------|---------|
| `--gs-color-brand` | `var(--a-color-brand)` | `#C74634` (Oracle Red) | Trigger button, accent, Action Buttons |
| `--gs-color-header-bg` | `var(--a-color-neutral-10)` | Dark neutral | Panel header background |
| `--gs-color-panel-bg` | `#FFFFFF` | White | Chat panel body |
| `--gs-color-text-primary` | `var(--a-color-text)` | Dark gray | Response text, labels |
| `--gs-color-text-secondary` | `var(--a-color-text-muted)` | Medium gray | Timestamps, secondary info |
| `--gs-color-border` | `var(--a-color-border)` | Light gray | Panel border, dividers |
| `--gs-color-question-bg` | `var(--a-color-neutral-2)` | Off-white | Question button background |
| `--gs-color-question-hover` | `var(--a-color-neutral-4)` | Light gray | Question button hover state |
| `--gs-color-loading` | `var(--a-color-brand)` | Brand color | Typing indicator dots |
| `--gs-color-error` | `var(--a-color-danger)` | Red | Edge case / error state |

**Cách override khi có brand color:**
```css
/* greensys-widget.css — thay thế block này khi có brand color */
:root {
  --gs-color-brand: #YOUR_BRAND_COLOR;
  --gs-color-header-bg: #YOUR_HEADER_COLOR;
}
```

### Typography System

**Strategy**: Kế thừa hoàn toàn typography của APEX Universal Theme — widget trông đồng nhất với toàn bộ giao diện APEX, không cần font riêng.

| Yếu tố | CSS Value | Dùng cho |
|--------|-----------|----------|
| Font family | `var(--a-font-body)` | Toàn bộ widget |
| Panel header title | `14px / 600 weight` | "GreenSys" trong header |
| Module label | `13px / 500 weight` | Tên module (Sản xuất, CRM) |
| Question button | `13px / 400 weight` | Text câu hỏi gợi ý |
| Response body | `13px / 400 weight` | Nội dung hướng dẫn |
| Action Button | `12px / 500 weight` | Label button redirect APEX |
| Loading text | `12px / 400 weight / italic` | "Đang tìm kiếm...", "Đang xử lý..." |

**Line height**: `1.5` cho response body — đảm bảo đọc thoải mái khi hướng dẫn nhiều bước.

### Spacing & Layout Foundation

**Base unit**: `8px` — chuẩn enterprise, nhất quán với APEX Universal Theme.

**Widget dimensions:**
- Trigger button: `48×48px` (đủ lớn để bấm, không quá to)
- Panel width: `400px` fixed — đủ rộng cho Action Buttons multi-step
- Panel height: `520px` max, `auto` min — scroll nếu response dài
- Panel position: `bottom: 80px; right: 24px` (không che bottom bar của APEX)

**Internal spacing:**
```
Panel padding:        16px (top/bottom/sides)
Header height:        48px
Module buttons gap:   8px
Question list gap:    6px
Response padding:     12px
Action Buttons gap:   8px
Action Button height: 32px
```

**Layout principles:**
1. **Compact by default**: Widget nhỏ gọn, chỉ mở rộng khi cần — không chiếm APEX
2. **Scroll within panel**: Panel height cố định, nội dung scroll bên trong — không đẩy layout APEX
3. **8px grid alignment**: Tất cả spacing là bội số của 8px → nhất quán, dễ maintain

### Accessibility Considerations

- **Target**: WCAG 2.1 AA minimum — chuẩn enterprise nội bộ
- **Contrast**: APEX Universal Theme đảm bảo contrast ratio ≥ 4.5:1 cho text thường
- **Khi override brand color**: Cần verify contrast ratio của `--gs-color-brand` trên white background trước khi deploy
- **Focus states**: Kế thừa APEX focus ring styles (`:focus-visible`) — không tự implement
- **Font size**: Không dùng font nhỏ hơn `12px` trong widget
- **Touch target**: Trigger button `48×48px` đạt chuẩn minimum touch target (dù desktop-first, vẫn đảm bảo accessibility)

## Design Direction Decision

### Design Directions Explored

4 directions được tạo và so sánh qua HTML interactive mockup (`ux-design-directions.html`), mỗi direction thể hiện đầy đủ 6 trạng thái: trigger, module selection, question list, loading, response + action buttons, edge case.

| Direction | Đặc điểm | Verdict |
|-----------|----------|---------|
| 1 · Oracle Classic | Header tối #1B1C2E, accent đỏ Oracle, góc 8px | ✅ **Chọn** |
| 2 · APEX Native | Xám trung tính, góc vuông, zero accent | Không chọn |
| 3 · Modern Elevated | Header trắng + border đỏ, góc 16px, pill buttons | Không chọn |
| 4 · Compact Pro | 360px, module chips ngang, spacing chặt | Không chọn |

### Chosen Direction

**Direction 1 · Oracle Classic**

Widget GreenSys sẽ theo mô hình Oracle Classic:
- **Floating trigger button**: Tròn 52×52px, màu `--gs-color-brand` (Oracle Red #C74634), góc dưới-phải
- **Panel**: 400px rộng, border-radius 8px, box-shadow rõ
- **Header**: Background `#1B1C2E` (dark navy), title "GreenSys Assistant" màu trắng, online indicator dot xanh, nút close
- **Body**: Nền trắng, padding 16px
- **Module selection**: Grid 2 cột, button style với hover đỏ nhẹ
- **Question list**: Vertical list, border button, hover đổi màu brand
- **Response**: Structured text, numbered steps, Action Buttons rectangular màu brand
- **Loading**: Animated dots 3 chấm + text trạng thái italic
- **Edge case**: Icon + message + nút "Tạo ticket Support" màu header

### Design Rationale

1. **Familiar trust**: Oracle Classic gần nhất với Oracle Digital Assistant mà người dùng APEX đã biết → trust ngay lần đầu, không cần học UI mới
2. **Professional credibility**: Dark header tạo sự phân tách rõ ràng giữa branding và nội dung — cảm giác "công cụ đáng tin", không phải chatbot thử nghiệm
3. **Consistent with inspiration**: Trực tiếp học từ oracle.com chatbot — toàn bộ pattern đã được Oracle validate
4. **Action Button visibility**: Rectangular buttons màu đỏ nổi bật trên nền trắng → người dùng dễ nhìn thấy và tin tưởng bấm
5. **Brand-ready**: Khi có brand color, chỉ cần override `--gs-color-brand` là toàn bộ direction thay đổi nhất quán

### Implementation Approach

Implement theo thứ tự component:
1. `.gs-widget-trigger` — floating button, z-index cao
2. `.gs-widget-panel` + `.gs-panel-header` — panel container + dark header
3. `.gs-module-grid` + `.gs-module-btn` — module selection screen
4. `.gs-question-list` + `.gs-q-btn` — question list screen
5. `.gs-loading-state` — dots animation + status text
6. `.gs-response-body` — markdown render + numbered steps
7. `.gs-action-buttons` — rectangular action buttons
8. `.gs-edge-state` — no-answer state + ticket button

## User Journey Flows

### Journey 1: Nhân viên mới — Tạo phiếu nhập sản xuất (Happy Path)

**Persona**: Minh — nhân viên kho tuần đầu, chưa biết quy trình.
**Goal**: Hoàn thành phiếu nhập sản xuất mà không cần gọi Support.
**Entry**: Oracle APEX đang mở, Minh thấy floating trigger button góc dưới-phải.

```mermaid
flowchart TD
    A([Mở Oracle APEX]) --> B[Thấy GreenSys trigger button\nGóc dưới-phải]
    B --> C[Click trigger button]
    C --> D[Panel mở — Module Selection\nHiển thị 4 module]
    D --> E[Chọn: Sản xuất]
    E --> F[Danh sách câu hỏi Sản xuất\n5-10 câu hỏi thường gặp]
    F --> G[Chọn: Cách tạo phiếu nhập SX?]
    G --> H[Loading state\nDots animation + Đang tìm kiếm...]
    H --> I{Response trong < 10s?}
    I -->|Có| J[Response: 9 bước + Action Buttons\nTừng bước có button tương ứng]
    I -->|Timeout| K[Error state\nThử lại / Liên hệ Support]
    J --> L[Đọc Bước 1: Tạo định mức\nClick Action Button]
    L --> M[Tab mới mở\nTrang Tạo định mức APEX]
    M --> N[Hoàn thành bước 1\nQuay lại tab GreenSys]
    N --> O[Click Action Button\nBước 2: Tạo đơn hàng bán]
    O --> P[... Lặp qua các bước ...]
    P --> Q([Hoàn thành tất cả bước\nPhiếu nhập SX tạo thành công])

    style A fill:#F0FDF4,stroke:#16A34A
    style Q fill:#F0FDF4,stroke:#16A34A
    style K fill:#FEF2F2,stroke:#DC2626
```

**UX Notes:**
- Header panel cập nhật label "Sản xuất" sau khi chọn module → progress indicator thụ động
- Widget vẫn mở ở tab gốc khi tab APEX mới được mở → không mất context
- Nút "Hỏi câu khác" hiển thị cuối response → dễ tiếp tục

---

### Journey 2: Nhân viên — Câu hỏi ngoài phạm vi DataLake (Edge Case)

**Persona**: Lan — nhân viên CRM, gặp lỗi hiển thị kỳ lạ chưa có trong DataLake.
**Goal**: Không bị bỏ lại — dù GreenSys không biết, vẫn có hướng giải quyết.
**Priority**: Đây là journey quan trọng nhất về emotional UX — "Yên tâm chờ đợi".

```mermaid
flowchart TD
    A([Lan gặp lỗi kỳ lạ\nBáo cáo CRM hiển thị sai]) --> B[Mở GreenSys widget]
    B --> C[Chọn module: CRM]
    C --> D[Chọn câu hỏi gần nhất\nhoặc câu hỏi liên quan nhất]
    D --> E[Loading state\nĐang tìm kiếm tài liệu...]
    E --> F{DataLake có thông tin?}
    F -->|Có — một phần| G[Response với thông tin liên quan\n+ gợi ý liên hệ Support nếu chưa đủ]
    F -->|Không| H[Edge case state\nIcon tìm kiếm + Thông báo rõ ràng]
    H --> I[Hiển thị:\nKhông tìm thấy thông tin về vấn đề này.\nĐây có thể là lỗi kỹ thuật.]
    I --> J[Nút: Tạo ticket Support\nNội dung điền sẵn tự động]
    J --> K[Lan click Tạo ticket Support]
    K --> L[Ticket tạo với:\n• Câu hỏi đã chọn\n• Module: CRM\n• Timestamp]
    L --> M[Confirmation message\nTicket #XYZ đã gửi đến Support]
    M --> N([Lan yên tâm chờ đợi\nKhông cảm thấy bị bỏ lại])

    style A fill:#FEF3C7,stroke:#D97706
    style N fill:#F0FDF4,stroke:#16A34A
    style H fill:#FEF2F2,stroke:#DC2626
```

**UX Notes:**
- Thông báo "Không tìm thấy" phải trung thực và không xin lỗi quá mức — professional tone
- Nút "Tạo ticket Support" luôn hiển thị ngay dưới message, không cần scroll
- Content ticket điền sẵn: người dùng không cần gõ lại bất kỳ thứ gì

---

### Journey 3: Admin/Dev — Cập nhật DataLake

**Persona**: Gia Huy — developer, cần cập nhật tài liệu sau khi quy trình thay đổi.
**Goal**: Upload tài liệu mới → hệ thống index → verify response cập nhật đúng.
**Interface**: Admin panel riêng, không phải widget chat.

```mermaid
flowchart TD
    A([Quy trình nghiệp vụ thay đổi\nCần cập nhật DataLake]) --> B[Truy cập Admin Panel\nGreenSys Management]
    B --> C[Vào mục: DataLake Management]
    C --> D[Upload tài liệu Markdown mới\nDrag & drop hoặc browse]
    D --> E{Định dạng hợp lệ?}
    E -->|Không — Word/PDF/Excel| F[Cảnh báo: Cần convert sang .md trước\n+ Hướng dẫn convert]
    E -->|Có — .md| G[Hệ thống xử lý tài liệu\nVector indexing... Progress bar]
    F --> D
    G --> H{Indexing thành công?}
    H -->|Lỗi| I[Error log + Gợi ý sửa\nReupload]
    H -->|Thành công| J[Tài liệu đã được index\nHiển thị metadata: tên, module, ngày]
    J --> K[Test interface\nGia Huy nhập câu hỏi liên quan]
    K --> L[Response mới hiển thị\nKiểm tra nội dung đúng không]
    L --> M{Response đúng?}
    M -->|Không| N[Chỉnh sửa tài liệu → Reupload]
    M -->|Có| O([DataLake cập nhật thành công\nGreenSys phản ánh quy trình mới])
    N --> D

    style A fill:#EFF6FF,stroke:#2563EB
    style O fill:#F0FDF4,stroke:#16A34A
    style I fill:#FEF2F2,stroke:#DC2626
```

**UX Notes:**
- Progress bar indexing quan trọng — file lớn có thể mất vài giây
- Test interface trong admin panel = widget chat thu nhỏ để test nhanh
- Error messages phải actionable — không chỉ "Lỗi", phải nói "Vì sao và làm gì tiếp"

---

### Journey Patterns

**Navigation Pattern — 3-Level Hierarchy:**
```
Trigger → Module → Question → Response
```
Mỗi level có nút "back" rõ ràng. Không có ngõ cụt.

**Escalation Pattern — Graceful Handoff:**
```
No answer found → Auto-fill ticket → Confirmation → Support receives
```
Người dùng không phải làm gì thêm ngoài 1 click.

**Progress Pattern — Passive Context:**
```
Panel header: "GreenSys — [Module đang chọn]"
```
Người dùng luôn biết mình đang ở module nào mà không cần thông báo riêng.

**Recovery Pattern — Always Reversible:**
- Mọi screen đều có nút back
- Widget đóng/mở không mất trạng thái (session-based)
- Tab APEX mở trong tab mới — không mất widget context

### Flow Optimization Principles

1. **3 clicks to response**: Trigger → Module → Question = response xuất hiện
2. **Zero re-entry**: Action Button pre-fills context → không cần nhập lại gì
3. **Persistent widget**: Widget vẫn mở khi tab APEX mới được mở
4. **Visible progress**: Header label + loading text = user biết ở đâu, đang làm gì
5. **Actionable errors**: Mọi error state đều có next step rõ ràng

## Component Strategy

### Design System Components

**Kế thừa từ APEX Universal Theme (không cần build):**
- CSS variables: color, typography, spacing tokens
- Focus ring styles (`:focus-visible`) — accessibility miễn phí
- Base reset/normalize từ APEX
- Scrollbar styling từ APEX theme

**Không dùng** APEX component library (buttons, forms, dialogs) — widget cần visual isolation hoàn toàn, dùng prefix `.gs-` cho mọi class.

### Custom Components

#### Group A — Widget Shell

**1. Widget Trigger Button** `.gs-widget-trigger`
- **Purpose**: Entry point duy nhất, luôn visible trên mọi trang APEX
- **Anatomy**: Circular 52×52px + SVG chat icon
- **States**: `default` → `hover` (scale 1.05) → `active` (scale 0.95)
- **Position**: `position: fixed; bottom: 80px; right: 24px; z-index: 9999`
- **Accessibility**: `aria-label="Mở GreenSys Assistant"`, `aria-expanded` toggle

**2. Widget Panel** `.gs-widget-panel`
- **Purpose**: Container chứa toàn bộ UI widget
- **Anatomy**: Box 400×520px max + border-radius 8px + box-shadow
- **States**: `hidden` → `visible` (slide-up animation 300ms)
- **Position**: `position: fixed; bottom: 148px; right: 24px; z-index: 9998`
- **Accessibility**: `role="dialog"`, `aria-label="GreenSys Assistant"`

**3. Panel Header** `.gs-panel-header`
- **Purpose**: Branding + context label + close action
- **Anatomy**: Dark bg `#1B1C2E` + status dot (green) + title + minimize button
- **Variants**: Default ("GreenSys Assistant") / Module-scoped ("Sản xuất")
- **Accessibility**: Close button `aria-label="Đóng GreenSys"`

#### Group B — Conversation Screens

**4. Module Button** `.gs-module-btn`
- **Purpose**: Điều hướng người dùng vào đúng module
- **Anatomy**: Card button 2-col grid + emoji icon + label
- **States**: `default` → `hover` (border brand, bg #FEF2F2)
- **Content guideline**: Label ngắn 1-2 từ + icon emoji

**5. Question Button** `.gs-q-btn`
- **Purpose**: Primary interaction — chọn câu hỏi
- **Anatomy**: Full-width button + text wrap + padding 10×12px
- **States**: `default` → `hover` (border brand) → `loading` (disabled)
- **Content guideline**: Câu hỏi < 80 ký tự, kết thúc bằng `?`
- **Accessibility**: `role="button"`, Enter/Space để chọn

**6. Loading State** `.gs-loading-state`
- **Purpose**: Quản lý expectation trong 0–10s xử lý
- **Anatomy**: 3 animated dots + status text italic
- **Behavior**: Text luân phiên mỗi 3s: "Đang tìm kiếm tài liệu..." → "Đang xử lý..." → "Đang chuẩn bị kết quả..."
- **Accessibility**: `aria-live="polite"` trên loading text

**7. Response Body** `.gs-response-body`
- **Purpose**: Hiển thị hướng dẫn từng bước từ LLM
- **Anatomy**: Question label tag + prose text + ordered list + action group
- **Rendering**: Server-side Markdown → HTML, sanitized
- **Accessibility**: Semantic HTML (`ol`, `li`, `p`)

**8. Action Button** `.gs-action-btn`
- **Purpose**: CTA chính — redirect đến trang APEX
- **States**: `default` (bg brand) → `hover` (bg brand-dark) → `focus` (outline 2px)
- **Behavior**: `window.open(apexUrl, '_blank')` on click
- **Content rule**: Label = tên trang APEX chính xác
- **Accessibility**: `aria-label="Mở trang [tên] trong tab mới"`

#### Group C — Edge Cases & Recovery

**9. Edge Case State** `.gs-edge-state`
- **Purpose**: Graceful failure — không bao giờ để người dùng ở ngõ cụt
- **Message**: "Tôi không tìm thấy thông tin về vấn đề này. Đây có thể là lỗi kỹ thuật."
- **Tone rule**: Professional, không xin lỗi quá mức
- **Accessibility**: `role="alert"`

**10. Support Ticket Button** `.gs-ticket-btn`
- **Purpose**: Escalation CTA với nội dung điền sẵn
- **Behavior**: POST ticket API `{question, module, userId, timestamp}`
- **States**: `default` → `loading` (disabled) → `success` ("Ticket #[ID] đã gửi")

**11. Back Navigation** `.gs-back-btn`
- **Purpose**: Luôn có thể quay lại màn hình trước
- **Anatomy**: Text button "← Đổi module" / "← Câu hỏi khác"

**12. Question Label Tag** `.gs-q-label`
- **Purpose**: Context — nhắc người dùng đang đọc câu trả lời cho câu hỏi nào

### Component Implementation Strategy

```
APEX Universal Theme CSS Variables
         ↓ kế thừa tokens
.gs-* custom CSS (prefix isolation)
         ↓
Group A (Shell) → Group B (Screens) → Group C (Edge Cases)
```

### Implementation Roadmap

**Phase 1 — Core Widget (MVP):**
1. Trigger Button + Panel open/close animation
2. Panel Header (2 variants)
3. Module Button + Module Selection Screen
4. Question Button + Question List Screen
5. Loading State (dots + text rotation)
6. Response Body (markdown render)
7. Action Button (new tab behavior)

**Phase 2 — Edge Cases & Polish:**
8. Edge Case State + Support Ticket Button
9. Back Navigation + Question Label Tag
10. Scroll behavior + Focus management

**Phase 3 — Admin Interface (sau MVP):**
11. File upload + Indexing progress bar
12. Admin test interface + Document list

## UX Consistency Patterns

### Button Hierarchy

GreenSys có 3 cấp độ button, mỗi cấp có visual weight riêng biệt:

| Cấp | Class | Visual | Dùng cho |
|-----|-------|--------|----------|
| **Primary** | `.gs-action-btn` | Filled brand color, white text | Action Buttons redirect APEX |
| **Secondary** | `.gs-module-btn` / `.gs-q-btn` | Outlined, hover brand | Module/Question selection |
| **Tertiary** | `.gs-back-btn` / `.gs-ticket-btn` | Text-only hoặc dark fill | Back nav, Support ticket |

**Rules:**
- Mỗi screen chỉ có **1 nhóm Primary** action buttons
- Primary buttons không được đặt cạnh nhau theo chiều dọc — phải wrap ngang
- Tertiary buttons không được dùng màu brand — tránh cạnh tranh với Primary

### Feedback Patterns

**Loading (đang xử lý):**
- Trigger ngay lập tức khi user click question (0ms delay)
- 3 dots animation + text trạng thái thay đổi mỗi 3s
- Nếu > 15s: hiển thị "Đang mất nhiều thời gian hơn bình thường..." + option "Thử lại"

**Success:**
- Response xuất hiện — không cần toast/notification riêng
- Support ticket: inline confirmation "Ticket #[ID] đã gửi" thay thế nút ticket

**Error:**
- Edge case: Edge Case component — không phải "error", là "không biết"
- Timeout: "Không thể xử lý lúc này. [Thử lại]" — button retry rõ ràng
- Không dùng màu đỏ cho edge case — đỏ chỉ dùng cho lỗi kỹ thuật thật sự

**Tone rule cho mọi feedback:** Factual, không xin lỗi: "Không tìm thấy", "Đang xử lý", "Đã gửi"

### Navigation Patterns

**Hierarchy:**
```
Module Screen ←→ Question Screen ←→ Response Screen
```
- Back button luôn ở top-left panel body, trước mọi content
- Close (×): đóng toàn bộ panel, không phải back
- State reset: đóng rồi mở lại = Module Selection screen mới

**Header context label:**
- Module Selection: "GreenSys Assistant"
- Question List + Response: "GreenSys — [Tên Module]"

### Loading & Empty States

- Loading trigger ngay lập tức (< 50ms sau click)
- Không bao giờ để blank panel trong lúc chờ
- Question list rỗng: "Chưa có câu hỏi nào — liên hệ admin." + nút Tạo ticket

### Interaction Patterns

- Minimum 32px height cho mọi interactive element
- Mọi clickable element có hover state + cursor pointer
- Transition 150ms trên hover states
- **Focus management**: Panel mở → focus vào header; Panel đóng → focus về trigger button
- Tab order: Header close → Module buttons → Question buttons → Back button

## Responsive Design & Accessibility

### Responsive Strategy

**GreenSys là desktop-first, không có yêu cầu mobile/tablet.**

Widget embedded trong Oracle APEX 24.2 — người dùng là nhân viên nội bộ dùng máy tính bàn/laptop tại văn phòng.

- Widget panel: `width: 400px` fixed — không thay đổi theo viewport
- Trigger button: `position: fixed` — luôn visible bất kể trang APEX nào
- Panel position: `bottom: 80px; right: 24px` — không che navigation APEX
- Panel height: `max-height: 520px` + internal scroll

### Breakpoint Strategy

```css
/* GreenSys widget — NO breakpoints needed */
/* Fixed-width, fixed-position, desktop-only */

/* Chỉ 1 defensive check cho màn hình < 480px */
@media (max-width: 480px) {
  .gs-widget-panel { width: calc(100vw - 32px); right: 16px; }
}
```

### Accessibility Strategy

**Target: WCAG 2.1 Level AA**

| Yêu cầu WCAG AA | Giải pháp |
|-----------------|-----------|
| Color contrast ≥ 4.5:1 | APEX Universal Theme tokens đạt chuẩn; verify khi có brand color |
| Keyboard navigation | Tab order xác định rõ; Enter/Space cho mọi button |
| Focus indicators | Kế thừa APEX `:focus-visible` ring |
| Touch targets ≥ 44×44px | Trigger 52px, question buttons full-width ≥ 44px height |
| Screen reader | `role`, `aria-label`, `aria-expanded`, `aria-live` trên mọi component |
| No keyboard trap | Escape key đóng panel, focus trở về trigger |

**ARIA key implementation:**
```html
<button class="gs-widget-trigger"
  aria-label="Mở GreenSys Assistant"
  aria-expanded="false" aria-controls="gs-panel">
<div id="gs-panel" role="dialog" aria-label="GreenSys Assistant" aria-modal="true">
<div class="gs-loading-state" aria-live="polite">Đang tìm kiếm...</div>
<div class="gs-edge-state" role="alert">Không tìm thấy thông tin...</div>
```

### Testing Strategy

- **Responsive**: Chrome DevTools tại 1280×800; Zoom 125%/150%
- **Automated**: axe DevTools — chạy sau mỗi component mới
- **Keyboard**: Tab through toàn bộ flow trước release
- **Screen reader**: NVDA + Chrome (Windows enterprise)
- **Color blind sim**: DevTools vision simulation trên Action Buttons

### Implementation Guidelines

**Developer checklist trước release mỗi component:**
```
□ cursor: pointer trên mọi interactive element
□ Min height 32px (actions), 44px (primary CTAs)
□ Focus visible trên keyboard navigation
□ aria-label trên icon-only buttons
□ aria-live="polite" trên loading states
□ role="alert" trên error/edge states
□ Escape key đóng panel
□ axe DevTools: 0 critical violations
□ Contrast ratio verified khi có brand color
```

**CSS unit rule**: Dùng `px` cho mọi widget CSS — tránh cascade từ APEX host page.
