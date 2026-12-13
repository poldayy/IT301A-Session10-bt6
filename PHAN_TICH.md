# Phân tích lỗi hàng chờ đóng gói Tiki

## 1. Enqueue
Sau ba lần thêm bằng mã cũ:

```text
head, tail -> TK101 -> TK103 -> None
              TK102 -> None (mất liên kết)
```

Sau lần thứ hai, tail vẫn là TK101. Lần thứ ba ghi đè TK101.next từ TK102 thành TK103. TK102 không còn truy cập được từ head, dù _size bằng 3. Sửa bằng cách cập nhật self.tail = node sau cả hai nhánh.

## 2. Peek
Sau khi sửa enqueue, tail trỏ TK103, nên peek cũ trả TK103 thay vì TK101. FIFO yêu cầu xem đầu hàng, do đó trả self.head.value. Khi rỗng vẫn báo IndexError("hàng đợi rỗng").

## 3. Dequeue và tái sử dụng hàng rỗng
Sau khi lấy TK103 bằng dequeue cũ, head = None, tail vẫn trỏ TK103, _size = 0. Enqueue TK104 thấy tail khác None nên gắn TK103.next = TK104, cập nhật tail thành TK104 nhưng head vẫn None. TK105 cũng không truy cập được từ head.

Sửa dequeue: sau khi chuyển head sang head.next, nếu head is None thì đặt tail = None. Enqueue dùng tail is None để nhận biết hàng rỗng vì bất biến của hàng đợi đúng là head và tail cùng None khi rỗng; khi không rỗng, tail trỏ nút cuối. Nhờ đó không cần duyệt chuỗi.

Test kiểm tra q.tail is None ngay sau khi lấy hết để bảo đảm bất biến, tránh lỗi khi thêm lại. Giá trị dequeue đúng chưa đủ chứng minh trạng thái bên trong đúng.

## 4. Big-O

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---|---|
| enqueue | O(1) | O(1) |
| dequeue | O(1) | O(1) |
| peek | O(1) | O(1) |
| size | O(1) | O(1) |

Không có tail, enqueue phải duyệt từ head đến cuối, O(n). Tổng bộ nhớ hàng đợi O(n).

## 5. Bộ dữ liệu thử

| Ca | Thao tác | Kết quả mong đợi |
|---|---|---|
| Một đơn | enqueue(A), peek(), dequeue() | A, A; size = 0; head và tail là None |
| Lấy hết rồi thêm lại | enqueue(A), dequeue(), enqueue(B), enqueue(C), dequeue(), dequeue() | A, B, C theo thứ tự lấy; size = 0; head và tail là None |
| Hàng rỗng | peek(), dequeue() | Cả hai báo IndexError("hàng đợi rỗng"); size = 0 |
| Xen kẽ | enqueue(A), enqueue(B), dequeue(), enqueue(C), peek(), dequeue(), dequeue() | Lấy A, xem B, lấy B rồi C; size = 0 |
