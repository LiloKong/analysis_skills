# 数据源与指标目录

优先级：本国官方机构/央行 > BIS、IMF、世界银行、OECD > 交易所与受监管披露 > 聚合平台 > 新闻。价格数据要记录时区、收盘定义、报价方向和供应商。

## 全球与跨国可比数据

| 模块 | 指标 | 首选来源 | 备注 |
|---|---|---|---|
| 汇率 | 双边现货、NEER、REER | BIS Statistics；各央行 | BIS 适合跨国可比 |
| 市场结构 | 现货、远期、掉期成交额 | [BIS Triennial Survey](https://www.bis.org/statistics/rpfx25_fx.htm) | 流动性、币种与参与者 |
| 国际收支 | 经常/金融账户、IIP | IMF BOP/IIP；本国机构 | 注意 BPM6 口径 |
| 宏观 | CPI、GDP、就业、财政、外债 | IMF、World Bank、OECD、统计局 | 月/季/年 |
| 储备 | 储备资产、外币流动性模板 | IMF；央行/财政部 | 总额不等于可用额 |
| 储备构成 | COFER | IMF | 全球储备货币需求 |
| 贸易 | DOTS/海关双边贸易 | IMF DOTS、UN Comtrade、海关 | 海关与 BOP 口径不同 |

## 美国/美元

- Federal Reserve/FRED：政策利率、收益率、广义美元指数、金融状况、互换工具。
- U.S. Treasury：TIC 跨境证券流、外汇报告、财政与国债数据。
- BEA/BLS：GDP、PCE、经常账户、CPI、就业。
- CFTC COT：期货仓位；不代表全球现货总仓位。
- CME 利率期货/OIS：隐含政策路径；必须保存抓取时点。

## 日本/日元

- Bank of Japan：时序数据、政策声明、展望报告、资金循环、短观。
- Japan Ministry of Finance：国际收支、证券跨境流、储备、[外汇干预历史](https://www.mof.go.jp/english/policy/international_policy/reference/feio/index.html)。
- Statistics Bureau/Cabinet Office：CPI、就业、家庭支出、GDP。

## 中国/人民币

- 中国人民银行：中间价、货币政策、储备、社融、利率。
- [国家外汇管理局](https://www.safe.gov.cn/en/DataandStatistics/)：BOP/IIP、储备、银行结售汇、跨境收付、外汇成交。
- 中国外汇交易中心：CNY 交易与基准；香港金管局及市场数据用于 CNH 流动性。
- 国家统计局、海关总署、财政部：价格、增长、贸易与财政。
- 分开保存 USD/CNY、USD/CNH、中间价、收盘、篮子指数。

## 欧元与英国

- ECB Data Portal、政策账户、SPF；Eurostat；欧盟委员会。
- Bank of England Database、政策报告；ONS。

## 风险与交叉验证

- 期权隐含波动、风险逆转、信用利差、跨币种基差、美元融资压力。
- 能源/大宗商品与贸易条件；净进口国和净出口国方向不同。
- 股指、银行股、主权 CDS、收益率曲线验证增长、信用和政策链。

## 每次最小数据包

1. 货币对日线至少 5 年，以及事件窗高频数据。
2. 两国政策利率、OIS/短端和 10 年收益率及同期限差。
3. CPI/核心通胀与预期；相对通胀和近似实际利差。
4. 经常账户、金融账户、IIP、储备与外币流动性。
5. 最新央行声明及公布前后隐含路径快照。
6. 波动率、风险逆转、仓位/资金流、关键交叉资产。
7. 干预、定盘、资本措施、外币债务和期限结构。

## 数据质量规则

- 保存原始值、单位、频率、调整方式、发布日期、观测期、来源 URL、抓取时间和版本。
- 初值与修订值并存；历史事件优先使用当时可获得的 vintage，避免前视偏差。
- 缺失值不默认填充。频率转换、同比/环比、年化、季调和币种换算写入 transformation。
- 相关性只发现线索；因果结论还需时序、机制、竞争解释与反证。
