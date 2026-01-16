# 心脏病预测机器学习项目

## Heart Disease Prediction using Machine Learning

---

## 项目简介

本项目使用UCI心脏病数据集，通过多种机器学习方法构建心脏病预测模型。项目完整展示了从**数据探索**到**模型构建**再到**结果分析**的全流程数据分析过程。

### 项目亮点

- **多模型对比**：实现6种主流机器学习算法
- **完整流程**：覆盖数据处理、建模、评估全过程
- **丰富可视化**：10+种图表直观展示分析结果
- **医疗应用**：心脏病预测具有重要实际意义

---

## 项目结构

```
├── heart_disease_prediction.ipynb  # 主分析Jupyter Notebook
├── README.md                        # 项目说明文档
```

---

## 分析框架

### 📊 第一部分：数据层面

| 步骤 | 内容 |
|------|------|
| 数据获取 | UCI心脏病数据集 (303样本, 14特征) |
| 探索性分析 | 数据分布、缺失值检测、异常值分析 |
| 特征分析 | 相关性分析、特征与目标变量关系 |
| 数据预处理 | 缺失值填充、特征标准化、数据集划分 |

### 🔧 第二部分：方法层面

实现以下机器学习模型：

| 模型 | 特点 |
|------|------|
| Logistic Regression | 线性模型，可解释性强 |
| Decision Tree | 树形结构，决策过程透明 |
| Random Forest | 集成学习，性能稳定 |
| SVM | 高维空间分类，泛化能力强 |
| KNN | 基于实例学习，简单直观 |
| XGBoost | 梯度提升，业界标杆 |

**超参数调优**：使用GridSearchCV + 5折交叉验证

### 📈 第三部分：分析层面

**评估指标**：
- 准确率 (Accuracy)
- 精确率 (Precision)
- 召回率 (Recall)
- F1分数 (F1-Score)
- AUC-ROC曲线

**结果分析**：
- 模型性能对比
- 特征重要性排序
- 混淆矩阵分析

---

## 数据集说明

**来源**：UCI Machine Learning Repository - Heart Disease Dataset

**特征描述**：

| 特征 | 描述 | 类型 |
|------|------|------|
| age | 年龄 | 连续 |
| sex | 性别 (1=男, 0=女) | 分类 |
| cp | 胸痛类型 (1-4) | 分类 |
| trestbps | 静息血压 (mm Hg) | 连续 |
| chol | 血清胆固醇 (mg/dl) | 连续 |
| fbs | 空腹血糖>120mg/dl | 分类 |
| restecg | 静息心电图结果 | 分类 |
| thalach | 最大心率 | 连续 |
| exang | 运动诱发心绞痛 | 分类 |
| oldpeak | ST段压低 | 连续 |
| slope | ST段斜率 | 分类 |
| ca | 主要血管数目 (0-3) | 分类 |
| thal | 地中海贫血类型 | 分类 |
| target | 心脏病诊断 (0/1) | 目标 |

---

## 可视化展示

项目包含以下可视化内容：

1. **数据分布图** - 直方图展示特征分布
2. **箱线图** - 异常值检测
3. **饼图/柱状图** - 目标变量分布
4. **相关性热力图** - 特征间关系
5. **KDE密度图** - 不同类别的特征分布对比
6. **模型性能对比图** - 多指标柱状图
7. **ROC曲线** - 分类器性能对比
8. **混淆矩阵** - 预测结果详细分析
9. **特征重要性图** - 关键特征排序
10. **雷达图** - 最佳模型综合性能

---

## 环境依赖

```python
# 数据处理
pandas >= 1.0.0
numpy >= 1.18.0

# 可视化
matplotlib >= 3.2.0
seaborn >= 0.10.0

# 机器学习
scikit-learn >= 0.23.0
xgboost >= 1.0.0  # 可选
```

### 安装依赖

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost
```

---

## 使用方法

1. **克隆/下载项目**
   ```bash
   cd your-project-folder
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```
   或手动安装：
   ```bash
   pip install pandas numpy matplotlib seaborn scikit-learn xgboost
   ```

3. **运行Notebook**
   ```bash
   jupyter notebook heart_disease_prediction.ipynb
   ```

4. **执行分析**
   - 依次运行所有单元格
   - 查看分析结果和可视化图表

---

## 预期结果

- **最佳模型准确率**：约 80-88%
- **F1分数**：约 0.80-0.88
- **AUC**：约 0.85-0.92

*注：实际结果可能因随机种子和数据划分略有差异*

---

## 项目总结

### 关键发现

1. **重要特征**：胸痛类型(cp)、最大心率(thalach)、运动诱发心绞痛(exang)对心脏病预测影响最大
2. **模型选择**：随机森林和XGBoost表现最为稳定
3. **数据洞察**：年龄与心脏病呈正相关，最大心率与心脏病呈负相关

### 改进方向

- 特征工程优化
- 深度学习方法探索
- 更多数据收集
- 模型集成策略

---

## 参考资料

- [UCI Heart Disease Dataset](https://archive.ics.uci.edu/ml/datasets/Heart+Disease)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [XGBoost Documentation](https://xgboost.readthedocs.io/)

---

## License

本项目仅供学习交流使用。

---

*Created with Python & Jupyter Notebook*
