# 基于 NeuroClaw 思路的 EEG 认知状态识别扩展实验

## 1. 项目定位

本项目是在 NeuroClaw 复现基础上进行的脑电方向扩展。NeuroClaw 强调可执行、可追踪、可复现的神经影像科研流程，本实验将这一思路迁移到 EEG 认知状态分析中，构建了一个从数据到报告的完整闭环。

## 2. 研究问题

本实验关注的问题是：能否利用 EEG 频域特征区分清醒状态与疲劳状态？

该任务可以对应到认知科学中的警觉性下降、注意资源变化和疲劳监测问题。后续如果接入 SEED-VIG 数据集，可以进一步转化为真实 EEG 警觉性识别任务。

## 3. 方法流程

实验流程如下：

1. 构造 EEG 风格 epoch 数据，包含清醒与疲劳两类。
2. 对每个 epoch 计算 Welch 功率谱密度。
3. 提取 delta、theta、alpha、beta、gamma 相对功率。
4. 构造左右脑不对称特征、global theta+alpha、global beta 和 fatigue ratio。
5. 使用随机森林分类器进行二分类。
6. 输出准确率、交叉验证结果、混淆矩阵和特征重要性。

## 4. 实验设置

- 任务类型：二分类 EEG 认知状态识别。
- 类别标签：alert、fatigued。
- epoch 数量：180。
- 通道数量：10。
- 采样率：128 Hz。
- epoch 长度：4 秒。
- 特征数量：56。
- 模型：Random Forest。
- 验证方式：留出测试集 + 五折交叉验证。

## 5. 实验结果

当前运行结果如下：

- 留出测试集准确率：0.9556。
- 五折交叉验证准确率：0.9389 ± 0.0208。

分类报告：

```text
              precision    recall  f1-score   support

       alert      0.957     0.957     0.957        23
    fatigued      0.955     0.955     0.955        22

    accuracy                          0.956        45
   macro avg      0.956     0.956     0.956        45
weighted avg      0.956     0.956     0.956        45
```

主要图表：

![Confusion matrix](../outputs/confusion_matrix.png)

![Feature importance](../outputs/feature_importance.png)

![Feature summary](../outputs/feature_summary.png)

## 6. 结果解释

模型最重要的特征包括 frontal theta、global beta、global theta+alpha 和 fatigue ratio。这与 EEG 疲劳研究中的常见现象一致：疲劳或警觉性下降时，theta/alpha 活动通常增强，而 beta 相关活动降低。

因此，该实验不仅完成了一个分类任务，也提供了较清晰的认知科学解释路径：从脑电频段变化推断认知状态变化。

## 7. 与 NeuroClaw 的关系

本项目可以作为 NeuroClaw 的一个 EEG cognitive decoding 扩展技能。它继承 NeuroClaw 的工作流理念：

- 可执行：一条命令完成实验。
- 可追踪：保留特征、指标和图表。
- 可解释：输出特征重要性和频段解释。
- 可扩展：可以替换为 SEED-VIG、SEED-IV 或自采 EEG 数据。

## 8. 局限性

当前版本使用合成 EEG 数据，主要用于验证流程、展示方法和形成可汇报原型。后续需要接入真实 EEG 数据集，进行跨被试验证、参数调优和统计显著性分析。

## 9. 下一步计划

1. 接入 SEED-VIG 数据，完成真实警觉性识别。
2. 引入 MNE 完成滤波、伪迹处理和 epoch 切分。
3. 增加跨被试验证，避免同一被试信息泄漏。
4. 扩展到 SEED-IV 情绪分类。
5. 将流程封装为 NeuroClaw 可调用的 EEG skill。
