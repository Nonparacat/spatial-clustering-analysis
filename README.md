# Spatial Clustering and Feature Analysis

## 项目简介

本项目是毕业论文项目的公开脱敏版，用于展示空间样本数据的清洗、特征构建、聚类分析与可视化解释流程。由于原始数据来自课题组/导师提供材料，公开仓库不包含原始数据，仅提供模拟样例数据和可复现分析代码。

## 业务/研究背景

在空间样本分析中，不同区域可能在生产力、气候、土壤和植被等特征上存在明显差异。本项目通过 Python 对空间样本进行数据清洗、标准化、聚类建模和结果解释，识别不同区域类型，并分析各类别样本的主要特征差异。

## 数据说明

公开仓库中的 `data_sample/sample_spatial_data.csv` 为模拟样例数据，不对应真实课题组数据。字段包括：

- `sample_id`：样本编号
- `latitude` / `longitude`：空间位置
- `productivity_index`：生产力指数
- `climate_index`：气候特征指数
- `soil_index`：土壤特征指数
- `vegetation_index`：植被特征指数

## 分析流程

1. 读取空间样本数据；
2. 检查缺失值和异常值；
3. 对数值特征进行缺失值填充和标准化处理；
4. 使用 K-Means 进行聚类分析；
5. 输出聚类标签、类别特征均值和可视化图表；
6. 根据聚类结果解释不同区域样本的特征差异。

## 使用工具

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib

## 仓库结构

```text
spatial-clustering-analysis/
├── README.md
├── data_dictionary.md
├── requirements.txt
├── data_sample/
│   └── sample_spatial_data.csv
├── src/
│   ├── generate_sample_data.py
│   └── spatial_clustering_analysis.py
├── figures/
│   ├── cluster_scatter.png
│   └── cluster_feature_means.png
└── report.md
```

## 快速运行

```bash
pip install -r requirements.txt
python src/spatial_clustering_analysis.py
```

运行后会在 `figures/` 文件夹下生成聚类散点图和类别特征均值图。

## 简历项目描述

**基于 Python 的空间数据聚类与特征分析项目｜独立完成｜2025.09-2026.03**

- 使用 Python 完成空间样本数据清洗、缺失值处理、变量标准化和特征构建；
- 基于多维特征指标使用 K-Means 进行聚类分析，识别不同区域类别并比较类别差异；
- 使用 Pandas、Scikit-learn 和 Matplotlib 输出聚类结果、类别特征对比图和分析结论，形成毕业论文核心分析流程。
