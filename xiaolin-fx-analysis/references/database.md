# 历史数据库

默认数据库为 `data/fx_history.sqlite`，也可用 `--db` 指定。只保存可追溯数据和分析版本，不替代原始文件归档。

## 表

- `series_catalog`：序列标识、来源、单位、频率、报价/变换元数据。
- `observations`：观测期、vintage、数值、抓取时间；修订值并存。
- `events`：政策、数据、地缘或市场事件及当时预期/实际。
- `cases`：分析窗口、结论、信心、信息截止点和产物路径。
- `case_drivers`：候选驱动、方向、周期、证据、反证与排序。
- `sources`：URL、发布机构、访问时间、校验值和原始文件位置。

## 使用

```bash
python3 scripts/fx_history.py init
python3 scripts/fx_history.py add-series --id fred:DFF --name "Fed funds effective rate" --unit percent --frequency daily --source-url https://fred.stlouisfed.org/series/DFF
python3 scripts/fx_history.py import-csv --series fred:DFF --file data/dff.csv --date-column DATE --value-column DFF --vintage 2026-08-30T00:00:00Z
python3 scripts/fx_history.py query --series fred:DFF --start 2025-01-01 --end 2026-12-31
python3 scripts/fx_history.py add-case --pair USD/JPY --start 2026-07-01 --end 2026-08-30 --title "日元波动复盘" --summary "主链摘要" --confidence medium
```

## 约定

- `series_id` 用 `provider:code`。日期用 ISO-8601；日内时点带时区。
- CSV 导入幂等；主键含 series、observation_time、vintage，不能覆盖旧 vintage。
- 原始文件放 `data/raw/<provider>/<retrieved-date>/`，派生文件放 `data/derived/`。
- 历史案例记录 `information_cutoff`，保证只用当时可得信息复盘。
