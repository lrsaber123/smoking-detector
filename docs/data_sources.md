# 数据来源记录

> 访问日期 = 第一次查看或下载该数据集页面的日期。

| 编号 | 来源名称/链接 | 类型 | 版本与数量 | 类别 | 是否有标注 | 许可/授权 | 访问日期 | 用途 |
|---|---|---|---|---|---|---|---|---|
| S1 | [Smoking Detection — kyunghee university](https://universe.roboflow.com/kyunghee-university-ada5d/smoking-detection-3gefl) | Roboflow 公开数据集 | 页面 7,071 张；已下载 v5：18,230 张（train 16,758 / valid 740 / test 732） | 页面 6 类；v5 导出为 1 类：`smoke` | 有，Object Detection | CC BY 4.0 | 2026-12-25 | 图片可作重标素材；原标签不采用 |
| S2 | [Smoking — Richie Lab](https://universe.roboflow.com/richie-lab/smoking-tasfx) | Roboflow 公开数据集 | 页面 5,786 张；已下载 v4：12,486 张（train 12,046 / valid 318 / test 122） | Cigarette、Person、Smoke、Vape、smoking（5 类） | 有，Object Detection | CC BY 4.0 | 2026-12-25 | 图片可作重标素材；原标签不采用 |
| S3 | [Smoking — UniHos Monitor](https://universe.roboflow.com/unihos-monitor-jq4ff/smoking-o8lph) | Roboflow 公开数据集 | 页面 442 张；已下载 v1：424 张（train 299 / valid 83 / test 42） | `0 NOT Smoking`、`1 Smoking`（2 类） | 有，Object Detection | CC BY 4.0 | 2026-12-28 | 当前候选训练集 |

## 备注

- **使用决定（2026-12-28）**：S1、S2 的图片保留，会用于 D2 采集；但它们原来的标签/框**不直接用于训练**，需要按统一规则重新手工标注为 `smoking`。S3 的 `Smoking` 标注已符合“人脸+手+香烟”的口径，可保留使用；如果不做单类转换，也可以直接按原始 2 类训练。
- **编号和目录**：原 S3（Cigarettes-reality-2）没有下载、不采用，已从表中移除；S3 编号现在对应 UniHos Monitor 数据集，和硬盘上的 `data\raw\s3\` 保持一致。旧的 S4 记录也是这同一个数据集，已合并成 S3，不再重复列。
- **S3 实测**：压缩包 `Smoking.v1i.yolov8.zip` 解压后是 424 张，而页面写 442 张，以导出的 424 张为准。train 299、valid 83、test 42；train 有 10 张空标签，valid 2 张，test 1 张。
- **S3 类别与框**：`data.yaml` 中 `names: ['NOT Smoking', 'Smoking']`。抽查看板时，`Smoking` 的框主要覆盖**人脸、手和香烟**，不要求完整上半身；`NOT Smoking` 的框主要覆盖未吸烟的人脸。两类没有在同一张图中同时出现。
- **S3 单类转换参考**：如果按原计划做单类 `smoking`，可以丢弃 class 0 的 `NOT Smoking` 框，只保留 class 1 并把它改成 class 0。这样训练集有 `Smoking` 210 张、负样本（原 NOT Smoking 79 张 + 空标签 10 张）89 张；valid 为 68 / 15；test 为 28 / 14。若保留原始两类标注，则不需要转换。
- **S3 水印风险**：抽查 12 张图时，至少 5 张可见图库水印（Getty Images、CanStockPhoto、dreamstime、PhotoDune 等）。数据集页面标的是 CC BY 4.0，但图片本身有图库水印，原始版权来源需要谨慎；图片不要上传到 GitHub，也不要在论文里当作自己拍摄的素材。
- **S1**：页面介绍有 6 个类别，但实际下载的 v5 导出只有 1 类 `smoke`（18,230 张）。抽查到的框主要落在香烟、烟头或烟雾等小区域，部分图片是拼图；原标签不用于当前目标，但图片仍可作为 D2 的原始素材，由我们按自己的规则重新标注。
- **S2**：实际下载 v4 有 12,486 张、5 类；`smoking` 类在全部数据中只涉及约 391 张图，抽查框只框手部/香烟等小区域；没有空标签负样本。原标签不用于当前目标，但图片仍可作为 D2 的原始素材，由我们按自己的规则重新标注。
- **版本与数量**：同一项目可能有多个 Dataset 版本。S1、S2 的“页面数量”和“实际下载版本数量”不同，表中都已分别写明。
- **许可**：三套均为 CC BY 4.0，可使用但需署名；论文和 README 引用时保留作者、来源链接和访问日期。

## D2 数据准备进度（2026-12-28）

- **可用已标注数据**：`data\clean\s3_single` 由 S3 转成单类 `smoking`，共 424 张：train 299（210 非空 / 89 空）、valid 83（68 / 15）、test 42（28 / 14）；标签类别编号只有 `0`。原 `data\raw\s3` 没有改动。
- **S1/S2 待标池**：`data\annotate\s1_s2_round1` 共 500 张，只放了图片和空的 `labels` 目录，没有沿用旧标签。`queue_manifest.csv` 记录每张图对应来源，图片名为 `q0001`–`q0500`。
  - 候选构成（只是筛选线索，不是新标签）：S2 旧标签含 Person+(Smoke 或 smoking) 的图片 300 张；S1 旧 `smoke` 图片 100 张；S2 旧标签只有 Person 的图片 100 张。
  - 前 50 张 `q0001`–`q0050` 为试标批次（30 张 S2 阳性线索、10 张 S1 阳性线索、10 张 S2 阴性线索）。
  - 标完这 500 张后，和 S3 的 424 张合起来共 924 张，接近原计划的 900–1000 张；只标几十张达不到原目标。
- **标注口径**：单类 `smoking`，框住正在吸烟者可见的脸 + 手 + 香烟（不要求完整上半身）；多个吸烟者各一个框；未吸烟、只是拿烟但没吸烟动作的不标；拿不准、带明显水印、严重旋转、拼图或太模糊的图片跳过。
- **去重**：在选出的 500 张范围内做了感知哈希近似去重（Hamming<=4 不重复选）。`data\raw\s1`、`data\raw\s2` 原文件未改动。
