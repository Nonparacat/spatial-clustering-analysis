# Spatial Clustering Analysis Report

## 1. 分析目标

本项目基于模拟空间样本数据，完成数据清洗、特征标准化、聚类分析和结果解释，展示从原始数据到分析结论的完整数据分析流程。

## 2. 数据处理

- 对数值特征进行缺失值检查；
- 使用中位数填充缺失值；
- 对生产力、气候、土壤、植被等特征进行标准化；
- 使用 K-Means 对样本进行聚类分析。

## 3. 核心结果

运行 `src/spatial_clustering_analysis.py` 后，将生成：

- `figures/cluster_scatter.png`：空间聚类散点图；
- `figures/cluster_feature_means.png`：不同类别的特征均值对比图；
- `data_sample/sample_spatial_data_with_clusters.csv`：带聚类标签的样本数据。

## 4. 结论摘要

该项目展示了使用 Python 对空间样本进行清洗、建模和解释的完整流程。通过聚类分析，可以识别不同特征组合的区域类型，并进一步比较各类别在生产力、气候、土壤和植被指标上的差异。
