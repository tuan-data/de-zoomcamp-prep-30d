# Day 07 - Linux CLI vs Python Benchmark

Dataset: `day02-linux-cli/data/titanic.csv` (891 rows)

| Cách làm | Lệnh | Thời gian (`real`) |
| --- | --- | --- |
| Python (`csv.DictReader`) | `uv run python read_titanic.py` | 0m0.115 s |
| Linux CLI (`awk`) | `awk -F',' ... titanic.csv` | 0m0.015 s |

## Ghi chú
- `htop` đã cài và kiểm tra CPU/RAM thành công.
- File nhỏ nên cả hai đều rất nhanh; sự chênh lệch chủ yếu do thời gian khởi động môi trường Python/`uv`.