# 数据来源记录

> 访问日期 = 第一次查看或下载该数据集页面的日期。

| 编号 | 来源名称/链接 | 类型 | 版本与数量 | 类别 | 是否有标注 | 许可/授权 | 访问日期 | 用途 |
|---|---|---|---|---|---|---|---|---|
| S1 | [Smoking Detection — kyunghee university](https://universe.roboflow.com/kyunghee-university-ada5d/smoking-detection-3gefl) | Roboflow 公开数据集 | 7,071 张（页面 Images；Dataset versions 2） | smoke、person、cigarette、smoking、adult、cige（6 类） | 有，Object Detection | CC BY 4.0 | 2026-12-25 | 候选训练集 |
| S2 | [Smoking — Richie Lab](https://universe.roboflow.com/richie-lab/smoking-tasfx) | Roboflow 公开数据集 | 5,786 张（页面 Images；Dataset versions 4） | Smoke、Person、Cigarette、smoking、Vape（5 类） | 有，Object Detection | CC BY 4.0 | 2026-12-25 | 候选训练集 |
| S3 | [Cigarettes-reality-2 — Cigarette Detector](https://universe.roboflow.com/cigarette-detector/cigarettes-reality-2) | Roboflow 公开数据集 | 1,541 张（页面 Images；Dataset versions 3） | smoke、Cigarette、b（3 类） | 有，Object Detection | CC BY 4.0 | 2026-12-25 | 候选训练集 |

## 备注（下载前要看）

- **版本与数量**：三行数量都是页面顶部的 `Images` 总数。Roboflow 里同一个项目有多个 Dataset 版本，下载时请选定同一个版本；train/valid/test 各自多少张，导出后才精确知道。
- **S1 的 19,102 是旧模型训练集的数字**：页面上的示例模型卡片写着 `Dataset: .../4 (19102 images)`，那是那个旧模型训练时用的数据版本，不是当前项目页头显示的 7,071 张。之前记录 19,102 是混淆了这两处，现已按页面页头的 **7,071** 更正。
- **类别不是单类**：S1 有 6 类（含含义不明的 `cige`）、S2 有 5 类、S3 有 3 类（含含义不明的 `b`）。下载后要看标注样例，决定是否只保留 `smoking` / `Cigarette` 等需要的类。
- **许可**：三套均为 CC BY 4.0，可使用但需署名；论文和 README 引用时保留作者、来源链接和访问日期。
