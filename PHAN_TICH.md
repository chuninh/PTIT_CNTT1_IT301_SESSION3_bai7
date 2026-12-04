

1.Phân tích đầu vào và đầu ra

1.1. Đầu vào

Mỗi giao dịch có dạng:

    [mã giao dịch, số tiền]

Có hai danh sách:
- Sổ hệ thống.
- Sổ ngân hàng.

Thông tin nhập thêm:
- Sổ cần thêm giao dịch.
- Mã giao dịch.
- Số tiền.

1.2. Đầu ra

Chương trình cung cấp:
- Số giao dịch và tổng tiền của hai sổ.
- Kết quả thêm giao dịch.
- Danh sách giao dịch chỉ có ở hệ thống.
- Danh sách giao dịch chỉ có ở ngân hàng.
- Danh sách giao dịch lệch số tiền.
- Thời gian thực thi của hai giải pháp.

2.Phân tích các trường hợp biên

| Trường hợp | Cách xử lý |
|---|---|
| Hai sổ có thứ tự khác nhau | Đối soát theo mã giao dịch |
| Sổ hệ thống rỗng | Tất cả giao dịch ngân hàng chỉ có ở ngân hàng |
| Sổ ngân hàng rỗng | Tất cả giao dịch hệ thống chỉ có ở hệ thống |
| Cả hai sổ rỗng | Ba nhóm kết quả đều rỗng |
| Mã giao dịch sai | Báo lỗi mã giao dịch |
| Mã đã tồn tại trong sổ | Không cho thêm |
| Số tiền bằng 0 | Báo lỗi số tiền |
| Số tiền âm | Báo lỗi số tiền |
| Số tiền không phải số nguyên | Báo lỗi số tiền |
| Giao dịch cùng mã, khác tiền | Xếp vào nhóm lệch số tiền |
| Đối soát | Không làm thay đổi hai sổ gốc |

3.Hai giải pháp đối soát

3.1. Giải pháp 1: Duyệt lồng nhau

Ý tưởng:

Với mỗi giao dịch trong sổ hệ thống, tìm mã tương ứng trong sổ ngân hàng.

Nếu không tìm thấy thì giao dịch chỉ có ở hệ thống.

Nếu tìm thấy nhưng số tiền khác nhau thì giao dịch thuộc nhóm lệch số tiền.

Sau đó duyệt sổ ngân hàng để tìm các giao dịch không tồn tại trong sổ hệ thống.

Giả mã:

    Khởi tạo ba danh sách kết quả.

    Với mỗi giao dịch trong sổ hệ thống:
        Tìm mã giao dịch trong sổ ngân hàng.
        Nếu không tìm thấy:
            Thêm mã vào nhóm chỉ có ở hệ thống.
        Nếu tìm thấy nhưng tiền khác:
            Thêm vào nhóm lệch tiền.

    Với mỗi giao dịch trong sổ ngân hàng:
        Tìm mã trong sổ hệ thống.
        Nếu không tìm thấy:
            Thêm vào nhóm chỉ có ở ngân hàng.

    Sắp xếp các nhóm theo mã.
    Trả về kết quả.

Độ phức tạp:
- Thời gian: O(n * m).
- Bộ nhớ phụ: O(n + m) trong trường hợp lưu kết quả.

3.2. Giải pháp 2: Sắp xếp và hai con trỏ

Ý tưởng:

Tạo bản sao của hai sổ và sắp xếp theo mã giao dịch.

Sử dụng hai con trỏ i và j để duyệt đồng thời hai danh sách.

- Nếu mã bên hệ thống nhỏ hơn: chỉ có ở hệ thống.
- Nếu mã bên ngân hàng nhỏ hơn: chỉ có ở ngân hàng.
- Nếu hai mã bằng nhau: so sánh số tiền.
- Khi một danh sách hết phần tử, đưa các phần tử còn lại vào nhóm tương ứng.

Minh họa:

Sổ hệ thống sau sắp xếp:

    VP1001  VP1002  VP1003  VP1005  VP1006

Sổ ngân hàng sau sắp xếp:

    VP1001  VP1002  VP1003  VP1004  VP1006

Kết quả:

    Chỉ có ở hệ thống: VP1005
    Chỉ có ở ngân hàng: VP1004
    Lệch số tiền: VP1003

Giả mã:

    Tạo bản sao hai sổ.
    Sắp xếp hai bản sao theo mã giao dịch.

    i = 0
    j = 0

    Trong khi i và j còn nằm trong danh sách:
        Nếu mã hệ thống nhỏ hơn mã ngân hàng:
            Thêm vào nhóm chỉ có ở hệ thống.
            Tăng i.

        Nếu mã hệ thống lớn hơn mã ngân hàng:
            Thêm vào nhóm chỉ có ở ngân hàng.
            Tăng j.

        Nếu hai mã bằng nhau:
            So sánh số tiền.
            Nếu khác nhau:
                Thêm vào nhóm lệch tiền.
            Tăng cả i và j.

    Đưa các phần tử còn lại vào nhóm tương ứng.
    Trả về kết quả.

Độ phức tạp:
- Sắp xếp: O(n log n + m log m).
- Duyệt hai con trỏ: O(n + m).
- Tổng thời gian: O(n log n + m log m).
- Bộ nhớ phụ: O(n + m).

4.So sánh hai giải pháp

| Tiêu chí         | Giải pháp 1                  | Giải pháp 2                          |
|------------------|------------------------------|--------------------------------------|
| Tốc độ           | O(n*m), chậm khi dữ liệu lớn | O(n log n + m log m), nhanh hơn      |
| Bộ nhớ phụ       | O(n+m) cho kết quả           | O(n+m) cho bản sao và kết quả        |
| Độ dễ đọc        | Dễ hiểu, dễ viết             | Cần hiểu cách sắp xếp và hai con trỏ |
| Dễ bảo trì       | Dễ sửa với dữ liệu nhỏ       | Có cấu trúc rõ ràng, dễ mở rộng      |
| Phù hợp bối cảnh | Dữ liệu ít                   | Dữ liệu lớn, ngày sale               |

5.Kết quả Benchmark

Chạy chức năng 4 để lấy số đo thực tế trên máy tính.

| n     | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:   |-----------------:|-----------------:|
| 1.000 | 92.527           | 1499             |
| 2.000 | 267.033          | 1.551            |
| 4.000 | 952.828          | 3.416            |
