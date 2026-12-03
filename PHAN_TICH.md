# Phân tích và thiết kế: báo cáo chi tiêu theo cây danh mục

## 1. Input / Output

Một danh mục có dạng `(tên, items)`:

- `tên` là `str`.
- `items` là `list`; mỗi phần tử là một số nguyên (số tiền, số âm là hoàn tiền) hoặc một danh mục con có cùng dạng `(tên, items)`.

Cây là hữu hạn, không có chu trình, tối đa 300 cấp. Các hàm chỉ đọc dữ liệu, không sửa `category` hay các list bên trong.

### 1.1. `category_total(category)`

**Input:** một danh mục `(tên, items)`.
**Output:** `int` là tổng tất cả số tiền trong danh mục và mọi danh mục con.

| Trường hợp | Input | Output |
|---|---|---|
| Thường, lá | `("Hóa đơn", [350000, 220000])` | `570000` |
| Thường, nhiều cấp | cây `JUNE` | `985000` |
| Bẫy 1 — hoàn tiền | `("Cà phê", [45000, 30000, -30000])` | `45000` |
| Bẫy 2 — danh mục rỗng | `("Giải trí", [])` | `0` |
| Bẫy 3 — tên gõ lệch | `("Xe ôm", [25000, 40000])` | `65000` (tên không tham gia tính tổng) |
| Bẫy 4 — tên trùng | `("Gốc", [("A", [("Phí", [1000])]), ("Phí", [2000])])` | `3000` |
| Bẫy 5 — sâu 300 cấp | dây 300 danh mục, mỗi danh mục có `1000` | `300000` |

### 1.2. `report_lines(category, level=0)`

**Input:** một danh mục và `level` (mặc định `0`).
**Output:** `list[str]`; mỗi danh mục đúng một dòng `<thụt lề><tên>: <tổng>đ`, thụt lề là `2 * level` dấu cách. Danh mục cha đứng trước con, các con theo đúng thứ tự trong `items`.

Với cây tháng 6, kết quả đúng là:

```text
["Tháng 6: 985.000đ",
 "  Ăn uống: 250.000đ",
 "    Cà phê: 45.000đ",
 "  Di chuyển: 165.000đ",
 "    Xe ôm: 65.000đ",
 "    Xăng: 100.000đ",
 "  Hóa đơn: 570.000đ",
 "  Giải trí: 0đ"]
```

| Trường hợp | Input | Output |
|---|---|---|
| Thường | `JUNE` | 8 dòng như trên |
| Bẫy 1 — hoàn tiền | `JUNE` | dòng `"    Cà phê: 45.000đ"`; `"  Di chuyển: 165.000đ"` |
| Bẫy 2 — rỗng | `JUNE` | vẫn có dòng cuối `"  Giải trí: 0đ"`, không bị bỏ qua |
| Bẫy 3 — tên gõ lệch | `JUNE` | báo cáo không phụ thuộc ô tìm kiếm; tên in đúng như dữ liệu: `"    Xe ôm: 65.000đ"` |
| Bẫy 4 — tên trùng | `("Gốc", [("A", [("Phí", [1000])]), ("Phí", [2000])])` | `["Gốc: 3.000đ", "  A: 1.000đ", "    Phí: 1.000đ", "  Phí: 2.000đ"]` |
| Bẫy 5 — sâu 300 cấp | dây 300 danh mục | 300 dòng; dòng cuối có 598 dấu cách rồi `"Cấp 300: 1.000đ"` |

### 1.3. `find_path(category, name)`

**Input:** một danh mục gốc và `name` cần tìm.
**Output:** `str` là đường dẫn từ gốc tới danh mục đầu tiên (theo thứ tự báo cáo) có tên trùng sau `normalize`, các tên nối bằng `" > "`; không tìm thấy thì `None`.

| Trường hợp | Input | Output |
|---|---|---|
| Thường | `find_path(JUNE, "Xe ôm")` | `"Tháng 6 > Di chuyển > Xe ôm"` |
| Bẫy 1 — hoàn tiền | `find_path(JUNE, "Cà phê")` | `"Tháng 6 > Ăn uống > Cà phê"` (hoàn tiền không ảnh hưởng đường dẫn) |
| Bẫy 2 — danh mục rỗng | `find_path(JUNE, "Giải trí")` | `"Tháng 6 > Giải trí"` |
| Bẫy 3 — gõ lệch | `find_path(JUNE, " xe  ÔM ")` | `"Tháng 6 > Di chuyển > Xe ôm"` |
| Bẫy 3 — tìm tên gốc | `find_path(JUNE, "tháng 6")` | `"Tháng 6"` |
| Bẫy 4 — tên trùng | `find_path(("Gốc", [...]), "phí")` | `"Gốc > A > Phí"` (nhánh `A` đứng trước) |
| Bẫy 5 — sâu 300 cấp | `find_path(node, "cấp 300")` | `"Cấp 1 > Cấp 2 > ... > Cấp 300"`, có 299 lần `" > "` |
| Không tìm thấy | `find_path(JUNE, "Du lịch")` | `None` |

### 1.4. `category_report(category)`

**Input:** một danh mục gốc.
**Output:** `str` gồm các dòng của `report_lines` nối bằng `"\n"`, không có `"\n"` ở cuối (hàm `print` khi in mới thêm xuống dòng cuối).

| Trường hợp | Input | Output |
|---|---|---|
| Thường | `JUNE` | đúng 8 dòng như mục 1.2, nối bằng `"\n"` |
| Bẫy 1 — hoàn tiền | `JUNE` | chuỗi có `"    Cà phê: 45.000đ"` |
| Bẫy 2 — rỗng | `JUNE` | chuỗi kết thúc bằng `"  Giải trí: 0đ"` |
| Bẫy 3 — tên gõ lệch | `JUNE` | nội dung không đổi; chỉ `find_path` dùng `normalize` |
| Bẫy 4 — tên trùng | `("Gốc", [...])` | `"Gốc: 3.000đ\n  A: 1.000đ\n    Phí: 1.000đ\n  Phí: 2.000đ"` |
| Bẫy 5 — sâu 300 cấp | dây 300 danh mục | 300 dòng, 299 ký tự `"\n"`, dòng cuối thụt 598 dấu cách |
| Số âm trong danh mục con | `("Gốc", [1500, ("Con", [-500])])` | `"Gốc: 1.000đ\n  Con: -500đ"` |

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

Ba câu hỏi kiểm tra một hàm đệ quy:

1. **Trường hợp cơ sở là gì?** Khi nào hàm dừng mà không gọi lại chính nó?
2. **Bài toán được chia nhỏ và ghép lại thế nào?** Kết quả của các danh mục con được dùng ra sao?
3. **Mỗi lời gọi có luôn tiến về trường hợp cơ sở không?** Cây hữu hạn nên mỗi lần xuống một cấp là tiến gần lá hơn.

| Hàm | 1. Cơ sở | 2. Chia nhỏ và ghép | 3. Tiến về cơ sở | Độ sâu call stack lớn nhất |
|---|---|---|---|---|
| `category_total` | Danh mục không còn danh mục con: chỉ cộng các số trong `items`; `[]` cho `0`. | `total = tổng các số của chính nó + tổng(category_total(con))` cho từng con. | Mỗi lời gọi đi xuống một cấp; cây hữu hạn nên tới lá thì dừng. | `D` frame (`D = 300` ở bẫy 5). |
| `report_lines` | Danh mục không có con: trả về đúng một dòng của chính nó. | `[dòng của nó] + nối(report_lines(con, level + 1))` theo thứ tự `items`. | `level` tăng 1 và cây con nhỏ hơn; tới lá thì không gọi tiếp. | `D` frame của `report_lines`; khi nó gọi `category_total` lồng bên trong, tổng cộng tối đa `D + 1` frame (300 cấp: 301). |
| `find_path` | Tên tại nút hiện tại trùng `name` thì trả về tên nút; nếu là lá mà không trùng, vòng lặp kết thúc và trả `None`. | Với từng con theo thứ tự: nếu `find_path(con)` khác `None` thì trả `tên hiện tại + " > " + kết quả con`; nếu tất cả đều `None` thì trả `None`. | Mỗi lời gọi xuống một cấp; tới lá hoặc tới nút trùng thì dừng. | `D` frame (300 ở bẫy 5); sau khi tìm thấy thì lui dần về. |

**Hàm viết bằng vòng lặp:** `category_report` không đệ quy. Nó gọi `report_lines` một lần rồi dùng `"\n".join(...)` để nối các dòng. Không cần đệ quy ở đây vì toàn bộ việc duyệt cây đã nằm trong `report_lines`; nếu viết đệ quy lần nữa sẽ lặp lại cùng phép duyệt, dễ làm sai thứ tự hoặc thụt lề, và tốn thêm stack vô ích. Việc nối chuỗi chỉ là thao tác tuyến tính trên list dòng.

Ba hàm `category_total`, `report_lines`, `find_path` được viết đệ quy vì dữ liệu tự lồng vào chính nó; cách viết này bám sát định nghĩa danh mục. Với giới hạn 300 cấp, độ sâu 300–301 frame vẫn dưới giới hạn đệ quy mặc định của Python (1000), nên không cần thay bằng ngăn xếp thủ công. Hàm `money` là hàm có sẵn, tự đệ quy theo số chữ số (với `985000` chỉ sâu 2 lời gọi), được giữ nguyên.

## 3. Cây danh mục tháng 6 và thứ tự lời gọi `report_lines`

Các số trong ngoặc là thứ tự lời gọi `report_lines`; các số tiền là lá dữ liệu, không phải lời gọi:

```text
(1) Tháng 6
├── (2) Ăn uống
│   ├── 120000
│   ├── (3) Cà phê
│   │   ├── 45000
│   │   ├── 30000
│   │   └── -30000
│   └── 85000
├── (4) Di chuyển
│   ├── (5) Xe ôm
│   │   ├── 25000
│   │   └── 40000
│   └── (6) Xăng
│       └── 100000
├── (7) Hóa đơn
│   ├── 350000
│   └── 220000
└── (8) Giải trí
```

Thứ tự lời gọi là **duyệt trước (pre-order)**: `report_lines` tạo dòng của chính nó trước, sau đó mới duyệt `items` từ trái sang phải và gọi đệ quy ngay khi gặp danh mục con. Vì dòng được thêm vào `result` ngay tại thời điểm gọi, thứ tự thêm dòng trùng khớp với thứ tự lời gọi:

1. Cha được thêm trước con vì dòng của cha được tạo trước vòng lặp con.
2. Con thứ nhất được xử lý xong (cả cây con của nó) rồi mới sang con thứ hai, vì vòng lặp `for` đi theo đúng thứ tự list.
3. Vì vậy 8 lời gọi cho ra đúng 8 dòng theo thứ tự: Tháng 6, Ăn uống, Cà phê, Di chuyển, Xe ôm, Xăng, Hóa đơn, Giải trí.

Nếu thêm dòng của cha sau khi xử lý con (post-order) thì báo cáo sẽ bị đảo thứ tự, không còn đúng yêu cầu "danh mục cha đứng trước danh mục con".

## 4. Giá trị trả về của `find_path` được truyền lên thế nào

`find_path` trả về **đường dẫn tương đối** tính từ nút hiện tại, không phải đường dẫn đầy đủ. Các tầng trên lần lượt ghép thêm tên của mình.

Ví dụ tìm `" xe  ÔM "` trong cây tháng 6:

| Nơi gọi | Kết quả |
|---|---|
| `find_path(Tháng 6)` | Không trùng; duyệt lần lượt các con. |
| `find_path(Ăn uống)` | Không trùng; `Cà phê` trả `None`; cả nhánh trả `None`. |
| `find_path(Di chuyển)` | Không trùng; gọi `find_path(Xe ôm)`. |
| `find_path(Xe ôm)` | Trùng sau chuẩn hóa → trả `"Xe ôm"` ngay. |
| `find_path(Di chuyển)` | Nhận `"Xe ôm"` khác `None` → trả `"Di chuyển > Xe ôm"`. |
| `find_path(Tháng 6)` | Nhận kết quả khác `None` → trả `"Tháng 6 > Di chuyển > Xe ôm"`. |

Cách truyền giá trị:

- **Khi tìm thấy:** nút trùng trả về tên của nó ngay lập tức. Tầng cha thấy kết quả khác `None` thì ghép `tên cha + " > " + kết quả con` rồi trả lên tiếp. Vì trả ngay, các nhánh phía sau không bị duyệt, nên danh mục đầu tiên theo thứ tự báo cáo luôn thắng.
- **Khi không tìm thấy:** nút con trả `None`; tầng cha kiểm tra `if child_result is not None` nên **không** ghép `None` vào đường dẫn, mà tiếp tục sang anh em kế tiếp. Nếu duyệt hết các con mà tất cả đều `None`, nút cha trả `None`. Cứ thế `None` đi lên nguyên vẹn tới gốc.
- **Bẫy tên trùng:** tại `("Gốc", [("A", [("Phí", [1000])]), ("Phí", [2000])])`, gốc duyệt con `A` trước. Trong `A`, `Phí` trùng nên trả `"Phí"`, rồi `A` trả `"A > Phí"`, gốc trả `"Gốc > A > Phí"`. Nhánh `Phí` thứ hai ở gốc không bao giờ được duyệt.

## 5. Độ phức tạp

Gọi:

- `N` là tổng số phần tử trong cây (cả số tiền và danh mục).
- `D` là số cấp danh mục lớn nhất (số danh mục trên đường dài nhất từ gốc tới lá).

| Hàm | Thời gian | Bộ nhớ (kể cả call stack) |
|---|---|---|
| `category_total` | `O(N)` — mỗi phần tử được thăm một lần. | `O(D)` cho call stack. |
| `report_lines` | `O(N·D)` trong trường hợp xấu nhất (xem lý do bên dưới). | `O(N·D)` cho các dòng (chủ yếu là dấu cách thụt lề ở cây dây) + `O(D)` stack. |
| `find_path` | `O(N)` phép thăm nút; nếu tính cả việc nối chuỗi đường dẫn thì thêm `O(D²)` ký tự, tức `O(N + D²)`. | `O(D)` cho stack và chuỗi tạm. |
| `category_report` | `O(N·D)` — gồm `report_lines` và phép nối chuỗi. | `O(N·D)` cho list dòng và chuỗi kết quả. |

**Vì sao `report_lines` là `O(N·D)`?** Mỗi danh mục `c` gọi `category_total(c)`, mà `category_total(c)` đi qua toàn bộ cây con của `c`. Một số tiền nằm ở độ sâu `d` sẽ bị cộng lại bởi `d` danh mục tổ tiên (kể cả danh mục trực tiếp chứa nó), nên tổng công là `O(N·D)`. Ngoài ra, mỗi dòng có thể có tới `2·level` dấu cách, nên riêng việc tạo chuỗi cũng là `O(N·D)` trong trường hợp xấu nhất.

**Số lần cộng với cây sâu `D` cấp, mỗi cấp một danh mục:** giả sử mỗi cấp có đúng một danh mục và một số tiền. `report_lines` gọi `category_total` ở cấp 1, 2, …, `D`. Lời gọi ở cấp `k` cộng `D - k + 1` số tiền. Vậy tổng số lần cộng là:

```text
D + (D - 1) + (D - 2) + ... + 1 = D(D + 1) / 2
```

Tức `O(D²)`. Với `D = 300`, đó là `300 × 301 / 2 = 45.150` lần cộng. Con số này chỉ là phần cộng số tiền; riêng dấu cách thụt lề của cây dây cũng là `O(D²)` ký tự.

**Cách giảm:** tính tổng một lần theo kiểu từ dưới lên rồi dùng lại. Có thể thêm hàm phụ `_report_with_total(category, level)` trả về `(danh_sách_dòng, tổng)`:

- Với mỗi con, gọi đệ quy một lần để lấy cả dòng và tổng của con.
- Cộng các số của chính nút với tổng của các con để được tổng của nút.
- Tạo dòng của nút, rồi ghép sau nó là các dòng con đã có.

Như vậy mỗi số tiền chỉ được cộng đúng một lần: phần cộng giảm từ `O(N·D)` xuống `O(N)`. `report_lines` chỉ cần lấy phần tử đầu của kết quả. Tổng thời gian vẫn có thể là `O(N·D)` nếu tính cả việc ghi dấu cách thụt lề (kích thước đầu ra ở cây dây vốn đã `O(D²)`), nhưng phần tính toán lặp lại không còn. Một cách khác là lưu tổng đã tính vào `dict` theo `id(category)` để tra cứu lại; cách này cũng không sửa dữ liệu đầu vào nhưng kém rõ ràng hơn cách trả tổng kèm dòng.

Với `find_path`, có thể chuẩn hóa `name` một lần rồi truyền xuống hàm phụ, thay vì gọi `normalize(name)` ở mỗi nút; đây là tối ưu nhỏ, không làm thay đổi kết quả.

## Nghiên cứu mở rộng

### JSON là gì và biểu diễn dữ liệu lồng nhau thế nào?

JSON (JavaScript Object Notation) là định dạng văn bản để trao đổi dữ liệu, không phụ thuộc ngôn ngữ lập trình. JSON được xây trên hai cấu trúc:

- **Object**: tập các cặp tên/giá trị, đặt trong `{ }`, tên là chuỗi đặt trong dấu nháy kép và ngăn với giá trị bằng `:`. Ví dụ `{"name": "Tháng 7", "items": []}`.
- **Array**: danh sách có thứ tự, đặt trong `[ ]`, các phần tử ngăn bằng dấu phẩy. Ví dụ `[1, 2, 3]`.

Một giá trị JSON có thể là chuỗi, số, `true`, `false`, `null`, object hoặc array. Vì object và array có thể chứa giá trị, JSON biểu diễn dữ liệu lồng nhau bằng cách đặt object/array bên trong object/array, không giới hạn số cấp về mặt cú pháp. Trong bài này, mỗi danh mục là một object có `"name"` và `"items"`; `"items"` là array chứa số tiền hoặc object danh mục con. Dùng array cho `items` là cố ý: array giữ thứ tự và cho phép tên trùng, đúng với yêu cầu báo cáo và bẫy 4. Nếu dùng object với tên danh mục làm khóa thì tên trùng sẽ đè nhau và thứ tự không được bảo đảm về mặt ngữ nghĩa.

### JSON có kiểu tuple không?

**Không.** JSON chỉ có object và array, không có tuple. Trong Python:

- `json.dumps` chuyển `tuple` thành **array** JSON, vì bảng chuyển đổi của module xếp `list, tuple` chung vào kiểu array. Ví dụ `json.dumps(("Thang 7", [1, (-2,)]))` cho `["Thang 7", [1, [-2]]]`.
- `json.loads` đọc array JSON thành **list**, không bao giờ tự tạo tuple. Vì vậy `json.loads('["Thang 7", [1, [-2]]]')` cho `['Thang 7', [1, [-2]]]` — cả tuple lồng bên trong cũng thành list.

Hệ quả: không thể gửi thẳng danh mục `(tên, items)` qua JSON rồi mong nhận lại đúng tuple. Sau khi `json.loads`, phải có một hàm đệ quy chuyển object `{"name", "items"}` về `(tên, list)`, và chuyển các object con tương tự. Đó chính là `json_to_category` trong `nghien_cuu.py`.

### `json.loads` và `json.dumps`

- `json.loads(s)`: nhận một chuỗi (hoặc `bytes`) chứa JSON, trả về đối tượng Python. Object → `dict`, array → `list`, chuỗi → `str`, số nguyên → `int`, số thực → `float`, `true`/`false`/`null` → `True`/`False`/`None`.
- `json.dumps(obj)`: nhận đối tượng Python, trả về chuỗi JSON. `dict` → object, `list`/`tuple` → array, `str` → string, `int`/`float` → number, `True`/`False`/`None` → `true`/`false`/`null`. Có các tham số hữu ích:
  - `ensure_ascii=False`: mặc định `True` nên ký tự không phải ASCII bị escape; ví dụ `json.dumps("Tháng 7")` cho `"Th\u00e1ng 7"`, còn với `ensure_ascii=False` thì giữ nguyên `"Tháng 7"`.
  - `indent=2`: in JSON nhiều dòng, dễ đọc.
  - `sort_keys=True`: sắp xếp khóa của object.
- `json.dump(obj, file)` và `json.load(file)` là phiên bản làm việc với tệp.

Một số điểm cần nhớ:

- Khóa của object JSON luôn là chuỗi. Nếu `dict` Python có khóa không phải chuỗi, `json.dumps` sẽ đổi khóa thành chuỗi, nên `loads(dumps(x))` có thể không bằng `x`.
- Nếu một object JSON có khóa trùng, mặc định `json.loads` giữ giá trị của khóa cuối cùng.
- JSON chuẩn không có comment, không cho dấu phẩy thừa ở cuối, chuỗi phải dùng nháy kép. Python có chấp nhận thêm `NaN`, `Infinity` khi mặc định, nhưng đó không phải JSON chuẩn.
- Module `json` của Python giữ thứ tự các cặp khóa theo thứ tự xuất hiện, nhưng về mặt chuẩn JSON object được xem là không có thứ tự. Vì vậy dữ liệu cần thứ tự (như danh sách danh mục con) nên đặt trong array.

### Chuỗi JSON tháng 7 đã dùng

```json
{
  "name": "Tháng 7",
  "items": [
    {
      "name": "Ăn uống",
      "items": [
        180000,
        {"name": "Cà phê", "items": [50000, 25000, -15000]},
        95000
      ]
    },
    {
      "name": "Di chuyển",
      "items": [
        {"name": "Xe ôm", "items": [30000, 35000]},
        {"name": "Xăng", "items": [120000]}
      ]
    },
    {
      "name": "Hóa đơn",
      "items": [400000, 250000]
    },
    {
      "name": "Giải trí",
      "items": []
    }
  ]
}
```

`nghien_cuu.py` làm theo ba bước:

1. `data = json.loads(JULY_JSON)` — chuỗi JSON trở thành `dict`/`list`/`int`.
2. `july = json_to_category(data)` — hàm đệ quy đổi từng object thành tuple `(tên, list)`; phần tử nào là `dict` thì gọi đệ quy, phần tử nào là số thì giữ nguyên. Trường hợp cơ sở là các số tiền (không phải `dict`); cây hữu hạn nên đệ quy dừng ở lá.
3. `print(category_report(july))` — dùng lại hàm báo cáo đã viết cho dữ liệu dạng tuple.

Kết quả chạy `python nghien_cuu.py`:

```text
Tháng 7: 1.170.000đ
  Ăn uống: 335.000đ
    Cà phê: 60.000đ
  Di chuyển: 185.000đ
    Xe ôm: 65.000đ
    Xăng: 120.000đ
  Hóa đơn: 650.000đ
  Giải trí: 0đ
```

Kiểm tra nhanh bằng tay: `Cà phê = 50000 + 25000 - 15000 = 60000`; `Ăn uống = 180000 + 60000 + 95000 = 335000`; `Di chuyển = (30000 + 35000) + 120000 = 185000`; `Hóa đơn = 650000`; tổng tháng 7 là `335000 + 185000 + 650000 = 1.170.000`.

### Cách kiểm chứng

Ngoài việc chạy `nghien_cuu.py`, các điểm về JSON đã được kiểm tra bằng Python:

```text
json.dumps(("Thang 7", [1, (-2,)]))  ->  ["Thang 7", [1, [-2]]]
json.loads('["Thang 7", [1, [-2]]]') ->  ['Thang 7', [1, [-2]]]   (list)
json.loads('{"name": "X", "items": [1, 2]}') -> dict, items là list
json.dumps("Tháng 7")                ->  "Th\u00e1ng 7"
json.dumps("Tháng 7", ensure_ascii=False) -> "Tháng 7"
```

### Nguồn đã đọc

1. Python Software Foundation, “json — JSON encoder and decoder”, tài liệu Python 3, https://docs.python.org/3/library/json.html (truy cập ngày 03/12/2026). Dùng cho bảng chuyển đổi Python ↔ JSON, `json.loads`, `json.dumps`, `ensure_ascii`, thứ tự và khóa trùng.
2. JSON.org, “Introducing JSON”, https://www.json.org/json-en.html (truy cập ngày 03/12/2026). Dùng cho định nghĩa object, array, giá trị lồng nhau và tính có thứ tự của array.

Phần nghiên cứu này ở mức AI-1: có tham khảo AI để gợi ý cách tra cứu, nhưng nội dung được đối chiếu với hai nguồn trên và tự chạy kiểm chứng bằng các lệnh Python ở mục “Cách kiểm chứng”.
