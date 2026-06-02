# NeuroClaw EEG Cognitive State Extension

这是一个面向 NeuroClaw 课题汇报的 EEG 认知状态分析扩展项目。项目把“复现 NeuroClaw”推进到一个可运行的小型研究闭环：生成 EEG 风格数据、提取脑电频段特征、训练认知状态分类器，并输出可用于汇报的图表和报告。

## 研究问题

能否基于 EEG 频域特征识别被试的认知状态，例如清醒与疲劳？

这个问题与 NeuroClaw 的脑电处理能力一致，也能自然延展到 SEED-VIG 的警觉性识别、SEED-IV 的情绪分类，以及后续真实 EEG 数据分析。

## 当前交付内容

- `src/neuroclaw_eeg_cog/`: EEG 模拟、特征提取、建模和可视化代码。
- `scripts/run_demo.py`: 一键运行完整实验。
- `outputs/`: 实验输出，包括特征表、指标、混淆矩阵和特征重要性图。
- `reports/experiment_report.md`: 可直接放进汇报的实验报告。
- `reports/presentation_outline.md`: 汇报 PPT 结构。
- `reports/neuroclaw_eeg_cognitive_state_extension.pptx`: 可编辑汇报 PPT。
- `neuroclaw_skill/eeg_cognitive_state_decoding.md`: 可迁移到 NeuroClaw 的技能设计说明。

## 快速运行

```powershell
python scripts\run_demo.py
```

生成汇报 PPT：

```powershell
node scripts\build_presentation.mjs
```

运行后会生成：

- `outputs/metrics.json`
- `outputs/synthetic_eeg_features.csv`
- `outputs/feature_importance.csv`
- `outputs/confusion_matrix.png`
- `outputs/feature_importance.png`
- `outputs/feature_summary.png`

## 当前实验结果

默认设置下，项目构造 180 个 4 秒 EEG epoch，10 个通道，提取 56 个频域与左右脑不对称特征。

- 留出测试集准确率：0.9556
- 五折交叉验证准确率：0.9389 ± 0.0208
- 关键特征：frontal theta、global beta、global theta+alpha、fatigue ratio

这些结果符合常见认知疲劳 EEG 解释：疲劳状态下 theta/alpha 活动增强，beta 活动降低。

## 后续接入真实数据

当前版本使用合成 EEG 数据，目的是保证没有真实数据集时也能完整演示方法链路。后续可以把 `simulate_cognitive_state_eeg` 替换为真实数据读取模块：

1. 用 MNE 或数据集官方脚本读取 EEG。
2. 保持输出格式为 `(n_epochs, n_channels, n_samples)`。
3. 标签保持 `0=alert, 1=fatigued`，或扩展为多分类情绪标签。
4. 复用现有 `extract_bandpower_features` 和 `train_evaluate_classifier`。

推荐真实数据方向：

- SEED-VIG：警觉性/疲劳识别。
- SEED-IV：四分类情绪识别。
- 自采 EEG：认知负荷、注意水平或任务表现预测。

## 对 NeuroClaw 的扩展价值

这个项目可以包装成 NeuroClaw 的一个 EEG cognitive decoding skill，使 NeuroClaw 不只停留在复现和基础处理，而是能完成一个小型认知科学任务：

数据输入 → EEG 预处理 → 频段特征提取 → 状态识别 → 可视化解释 → 报告生成。
