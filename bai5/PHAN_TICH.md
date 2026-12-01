# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders)   | Kết quả đúng         | Kết quả của mã AI | Sau khi sửa (hàm 1 / hàm 2) |
|----|--------------------------------|----------------------|-------------------|-----------------------------|
| 1  | [KH01, KH02, KH01], 2          | [KH01]               | []|               | [KH01]              
| 2  | [KH03, kh03 ,  KH03], 3        | [KH03]               | []|               | [KH03]
| 3  | [KH09, KH02, KH09, KH02], 1    | [KH02, KH09]         | [KH09, KH02]|     | [KH02, KH09]
| 4  | [kh02, KH01 , KH02, kh01], 2   | [KH01, KH02]         | []|               | [KH01, KH02]
| 5  | [], 1                          | []                   | []|               | []
| 6  | 50.000 đơn của 25.000 khách, 2 | 25.000 mã đã sắp xếp | Sai ngưỡng và chậm| Đúng

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi           | Nguyên nhân                                             |
|-----|-----------------------|-----------------------------|---------------------------------------------------------|
| 1   | Bộ 1                  | buyers.count(b) > min_orders| Khách đúng ngưỡng cũng phải được chọn, nên phải dùng >= |
| 2   | Bộ 2                  | buyers.count(b)             | KH03,kh03 và KH03 bị xem là ba mã khác nhau             |
| 3   | Bộ 3                  | result.append(b)            | Kết quả giữ thứ tự xuất hiện, không phải thứ tự tăng dần|

### Chạy tay lỗi 1
buyers = [KH01, KH02, KH01]`, `min_orders = 2
### Chạy tay lỗi 2
ba chuỗi KH03, kh03 , KH03 khác nhau nên mỗi chuỗi chỉ có số lần xuất hiện là 1. Sau strip().upper() cả ba đều thành KH03 và được đếm là 3
### Chạy tay lỗi 3
mã KH09 được thêm trước KH02, nên mã AI trả [KH09, KH02]. Sau khi gọi sort(), kết quả thành `[KH02, KH09]
## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau:

Số lần so sánh của `in result`:

Big-O thời gian: ... ; bộ nhớ phụ: ...

Thời gian đo với 50.000 đơn: ... giây (Python ..., máy ...)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI                   | Quyết định (giữ / sửa / loại bỏ) | Lý do                   |
|----------------------------------------|----------------------------------|-------------------------|
| Vòng lặp `for b in buyers`             |  Giữ                             | Cách làm dễ hiểu        |
| `buyers.count(b) > min_orders`         | Sửa                              | Đổi > thành >=          |
| `b not in result` và `append`          | Sửa                              | Dùng strip().upper()    |
| Giá trị trả về `result`                | Giữ                              | Tránh thêm trùng mã     |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Giữ, rồi thêm result.sort()      | Đảm bảo kết quả tăng dần|

## 5. Giải pháp thứ hai

Ý tưởng: chuẩn hóa mã, tạo bản sao rồi sắp xếp bản sao. Các mã giống nhau sẽ đứng cạnh nhau, chỉ cần quét một lần để đếm từng nhóm. Không dùng set, dict hay collections và không sửa list đầu vào

Mã giả:

| Tiêu chí                         | Mã AI đã sửa                      | Giải pháp thứ hai                  |
|----------------------------------|-----------------------------------|------------------------------------|
| Thời gian (Big-O)                | O(n²)                             | O(n log n)                         |
| Bộ nhớ phụ (Big-O)               | O(1) ngoài kết quả                | O(n)                               |
| Thời gian đo với 50.000 đơn      | Khoảng 39,125 giây                | Khoảng 0,013 giây                  |
| Dễ đọc                           | Dễ đọc hơn                        | Cần hiểu cách gom nhóm             |
| Phù hợp với 100 đơn / 50.000 đơn | 100 đơn / không phù hợp 50.000 đơn| Phù hợp cả hai, đặc biệt 50.000 đơn|

Giải pháp chọn cho báo cáo quý và lý do: chọn loyal_customers_fast vì dữ liệu gian hàng có thể lên tới 50.000 đơn và thời gian chạy nhanh hơn nhiều