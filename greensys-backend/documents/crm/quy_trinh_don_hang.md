---
title: "Quy trình tạo và quản lý đơn hàng CRM"
module: crm
questions:
  - "Cách tạo đơn hàng trong CRM?"
  - "Quy trình xử lý đơn hàng CRM như thế nào?"
  - "Làm thế nào để theo dõi trạng thái đơn hàng?"
action_buttons:
  - label: "Tạo đơn hàng"
    apex_url: "/f?p=&APP_ID.:CRM_DON_HANG:&SESSION."
  - label: "Danh sách đơn hàng"
    apex_url: "/f?p=&APP_ID.:CRM_DANH_SACH_DH:&SESSION."
  - label: "Báo cáo doanh số"
    apex_url: "/f?p=&APP_ID.:CRM_BAO_CAO:&SESSION."
---

# Quy trình tạo và quản lý đơn hàng CRM

## Bước 1: Tạo đơn hàng mới

Vào **CRM > Đơn hàng > Tạo đơn hàng**. Chọn khách hàng từ danh sách hoặc tạo khách hàng mới. Nhập thông tin sản phẩm/dịch vụ, số lượng, đơn giá. Hệ thống tự động tính tổng tiền.

## Bước 2: Xác nhận đơn hàng

Kiểm tra lại thông tin đơn hàng. Nhấn **Xác nhận** để chuyển trạng thái sang "Đã xác nhận". Hệ thống gửi email thông báo cho khách hàng (nếu được cấu hình).

## Bước 3: Xử lý và giao hàng

Vào **CRM > Đơn hàng > Danh sách** để theo dõi các đơn hàng đang xử lý. Cập nhật trạng thái khi bàn giao cho bộ phận giao vận. Ghi nhận ngày giao hàng thực tế.

## Bước 4: Theo dõi thanh toán

Vào **CRM > Thanh toán** để ghi nhận các khoản thanh toán của khách hàng. Cập nhật trạng thái thanh toán: Chưa thanh toán / Một phần / Đã thanh toán đủ.

## Bước 5: Hoàn tất đơn hàng

Khi khách hàng đã nhận hàng và thanh toán đủ, chuyển trạng thái đơn hàng sang **Hoàn tất**. Hệ thống tự động cập nhật báo cáo doanh số.

## Xem báo cáo doanh số

Vào **CRM > Báo cáo > Doanh số** để xem thống kê theo ngày/tháng/quý. Có thể lọc theo nhân viên kinh doanh, sản phẩm, hoặc khách hàng.

## Lưu ý

- Đơn hàng đã "Hoàn tất" không thể chỉnh sửa — liên hệ Support nếu cần điều chỉnh.
- Báo cáo được cập nhật theo thời gian thực khi có thay đổi trạng thái.
