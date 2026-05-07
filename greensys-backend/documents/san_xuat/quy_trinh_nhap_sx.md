---
title: "Quy trình tạo phiếu nhập sản xuất"
module: san_xuat
questions:
  - "Cách tạo phiếu nhập sản xuất?"
  - "Phiếu nhập sản xuất gồm những bước nào?"
  - "Quy trình nhập kho sản xuất như thế nào?"
action_buttons:
  - label: "Tạo định mức"
    apex_url: "/f?p=&APP_ID.:DINH_MUC:&SESSION."
  - label: "Tạo đơn hàng bán"
    apex_url: "/f?p=&APP_ID.:DON_HANG_BAN:&SESSION."
  - label: "Tạo kế hoạch SX"
    apex_url: "/f?p=&APP_ID.:KE_HOACH_SX:&SESSION."
  - label: "Tạo lệnh SX"
    apex_url: "/f?p=&APP_ID.:LENH_SX:&SESSION."
  - label: "Tạo phiếu nhập"
    apex_url: "/f?p=&APP_ID.:PHIEU_NHAP_SX:&SESSION."
---

# Quy trình tạo phiếu nhập sản xuất

Để tạo phiếu nhập sản xuất, bạn cần thực hiện đầy đủ các bước sau theo đúng thứ tự:

## Bước 1: Tạo định mức sản phẩm

Vào menu **Sản xuất > Định mức > Tạo định mức**. Nhập thông tin sản phẩm cần sản xuất, số lượng nguyên vật liệu cần thiết cho mỗi đơn vị sản phẩm. Lưu lại định mức.

## Bước 2: Tạo đơn hàng bán

Vào **Bán hàng > Đơn hàng > Tạo đơn hàng bán**. Nhập thông tin khách hàng, sản phẩm, số lượng, ngày giao hàng dự kiến. Xác nhận đơn hàng.

## Bước 3: Tạo kế hoạch sản xuất từ đơn hàng bán

Vào **Sản xuất > Kế hoạch > Tạo kế hoạch SX**. Chọn đơn hàng bán vừa tạo. Hệ thống tự động tính toán số lượng cần sản xuất. Xác nhận kế hoạch.

## Bước 4: Xem và duyệt kế hoạch sản xuất

Vào **Sản xuất > Kế hoạch > Danh sách kế hoạch**. Kiểm tra thông tin kế hoạch đã tạo. Duyệt kế hoạch nếu thông tin chính xác.

## Bước 5: Tạo lệnh sản xuất

Vào **Sản xuất > Lệnh SX > Tạo lệnh SX**. Chọn kế hoạch sản xuất đã duyệt. Nhập ngày bắt đầu và ngày kết thúc dự kiến. Lưu lệnh sản xuất.

## Bước 6: Tạo dự báo nguyên vật liệu

Vào **Sản xuất > Dự báo > Tạo dự báo**. Hệ thống tự động tính toán nhu cầu nguyên vật liệu dựa trên định mức và lệnh sản xuất.

## Bước 7: Ghi nhận lệnh sản xuất

Vào **Sản xuất > Lệnh SX > Ghi nhận**. Xác nhận lệnh sản xuất đã hoàn thành. Hệ thống cập nhật trạng thái.

## Bước 8: Ghi nhận nhật ký sản xuất

Vào **Sản xuất > Nhật ký > Ghi nhận nhật ký**. Nhập số lượng thực tế đã sản xuất, nguyên vật liệu đã sử dụng.

## Bước 9: Tạo phiếu nhập sản xuất

Vào **Sản xuất > Phiếu nhập > Tạo phiếu nhập**. Chọn lệnh sản xuất tương ứng. Hệ thống tự động điền số lượng từ nhật ký. Kiểm tra và xác nhận phiếu nhập. Lưu phiếu nhập kho.

## Lưu ý quan trọng

- Phải hoàn thành từng bước theo đúng thứ tự — không được bỏ qua bước nào.
- Nếu gặp lỗi ở bước nào, liên hệ Support để được hỗ trợ.
- Tất cả các bước đều lưu tự động sau khi nhấn nút Lưu/Xác nhận.
