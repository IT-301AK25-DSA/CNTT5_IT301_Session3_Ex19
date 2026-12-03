"""Nghiên cứu mở rộng: đọc cây danh mục tháng 7 từ JSON rồi in báo cáo.

JSON không có kiểu tuple. Một danh mục được biểu diễn bằng object
{"name": ..., "items": [...]}; các danh mục con nằm trong mảng "items".
json.loads trả về dict/list, nên cần hàm đệ quy đổi về dạng (tên, list)
mà các hàm trong danh_muc.py đang dùng.
"""

import json

from danh_muc import category_report


JULY_JSON = """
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
"""


def json_to_category(node):
    """Đổi object JSON {"name", "items"} thành (tên, list), đệ quy các danh mục con."""
    items = []

    for item in node["items"]:
        if isinstance(item, dict):
            items.append(json_to_category(item))
        else:
            items.append(item)

    return (node["name"], items)


def main():
    data = json.loads(JULY_JSON)
    july = json_to_category(data)
    print(category_report(july))


if __name__ == "__main__":
    main()
