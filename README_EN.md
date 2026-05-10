# Measuring China's Low-Altitude Economy Development Level and Regional Disparities in the New Era

## Overview

- **Competition**: National Statistical Modeling Contest for College Students (2025)
- **Category**: Undergraduate
- **Period**: 2012–2023
- **Coverage**: 30 provinces in China (excluding Hong Kong, Macau, Taiwan, and Tibet)
- **Keywords**: Low-Altitude Economy; Composite Indicator; Regional Disparity; Kernel Density Estimation; Markov Chain; Dagum Gini Coefficient; Spatial Spillover

---

## 1. Background

The low-altitude economy has emerged as a "third-dimension economic space" beyond land and sea, becoming a strategic frontier in global industrial competition. China's low-altitude economy has evolved from early general aviation experiments (2009) into a diverse ecosystem encompassing drone logistics, urban air mobility (UAM), low-altitude tourism, and an integrated manufacturing–operations–services value chain. Since 2021, over 16 provinces have issued high-quality development action plans, marking a decisive shift from **local pilots to national deployment**.

Despite this momentum, regional disparities remain severe: in 2023, the eastern region accounted for **62%** of national low-altitude economic output, while the western region contributed less than **15%**. This study constructs a multi-dimensional evaluation framework to systematically measure and diagnose these disparities.

---

## 2. Methodology

### 2.1 Indicator System

A 10-indicator evaluation system was built across three pillars, weighted via the **Entropy Weight Method** to avoid subjectivity:

| Pillar | Indicators | Weight |
|--------|------------|--------|
| **Market** | Number of enterprises, enterprise scale, R&D expenditure ratio, R&D personnel ratio | ~17% |
| **Policy** | Fiscal S&T expenditure, airspace certification, policy documents, reform pilots | ~46% |
| **Industry** | Drone industry scale, patent-holding enterprise ratio, valid patents | ~30% |

> The policy dimension holds the highest weight (46.07%); the "reform pilot" indicator alone accounts for **30.32%**, reflecting the policy-driven nature of this nascent sector.

### 2.2 Analytical Tools

| Method | Purpose |
|--------|---------|
| **Entropy Weight Method** | Objective weighting of indicators and composite scoring |
| **Kernel Density Estimation** | Dynamic evolution of the low-altitude economy distribution |
| **Markov Transition Matrix** | State transition patterns across development tiers |
| **Spatial Markov Matrix** | Spatial spillover effects conditioned on neighbors |
| **Dagum Gini Decomposition** | Decomposing overall disparity into within-region, between-region, and transvariation |
| **Quantile Classification** | Four-tier classification of 30 provinces |

### 2.3 Data & Software

- **Data sources**: China Statistical Yearbook, China S&T Statistical Yearbook, NBS, CAAC, Patenthub, National Enterprise Credit Information System. Missing values imputed via linear interpolation.
- **Software**: **Stata** (entropy weighting, data preparation), **Python** (Markov chain, spatial Markov, tier classification), **MATLAB** (kernel density plots), SPSS

---

## 3. Key Findings

### 3.1 Overall Trend: Staircase Growth with Stabilization

The national composite index grew at an **average annual rate of 17.3%**, marked by three phases:

| Phase | Period | Annual Growth | Characteristics |
|-------|--------|---------------|-----------------|
| Pilot Exploration | 2012–2018 | 15.8% | General aviation pilot projects dominated |
| Reform Acceleration | 2018–2021 | 30.6% | Airspace management reform unleashed rapid growth; Anhui surged 389% |
| Transition & Adjustment | 2021–2023 | −1.4% | Growth slowed; some leading provinces experienced correction |

### 3.2 Regional Pattern: Strong East, Weak West

| Region | Annual Growth | Characteristics |
|--------|---------------|-----------------|
| **East** | 18.3% | Guangdong, Jiangsu, Zhejiang lead; Guangdong hosts 28% of national drone enterprises |
| **Central** | 14.6% | Distinctive clusters: agricultural drones (Henan), low-altitude tourism (Hubei) |
| **West** | 12.8% | Infrastructure gap; bottom-ranked provinces ≈ 1/16 of Guangdong |

**Four-Tier Classification** (based on provincial average scores by quartile):

| Tier | Examples | Share of National Total |
|------|----------|------------------------|
| Tier 1 | Guangdong, Jiangsu | 47.8% |
| Tier 2 | Zhejiang, Shandong, Shanghai, Hubei (7 provinces) | 29.5% |
| Tier 3 | Anhui, Sichuan, Hebei (8 provinces) | 16.2% |
| Tier 4 | Guizhou, Yunnan, Shanxi (10 provinces) | 6.5% |

Tier 4's annual growth rate (4.3%) is only **one-fifth** of Tier 1's — the gap is widening.

### 3.3 Dynamic Evolution: Polarization and Path Dependence

- **Kernel density** reveals a persistent right tail and a dual-peak structure, indicating significant **gradient polarization**
- **Markov analysis** shows pronounced **path dependence**: provinces at both extremes have a ~55–60% probability of remaining in the same tier
- Middle tiers exhibit greater mobility (24–32% probability of upward transition), while ~28% of high-level provinces face downward risk

### 3.4 Spatial Spillover: Neighbor Effects Matter

- **Positive spillover**: Provinces neighboring Tier-1 regions see upward transition probabilities exceed 60%
- **Negative spillover**: Provinces neighboring Tier-4 regions have upward probabilities below 45%
- Evidence of **spatial club convergence** — similar-level provinces cluster geographically

### 3.5 Disparity Decomposition: Between-Region Gaps Dominate

- Overall Gini coefficient declined from **0.335 (2012) to 0.217 (2023)**
- **Between-region disparities** contribute ~50% of total inequality — the primary source
- Within-East disparities narrowed; within-Central disparities widened
- Post-2020, transvariation intensity rose, signaling cross-regional overlap (e.g., some western provinces overtaking central ones)

---

## 4. Conclusions & Policy Implications

### Core Conclusions

1. China's low-altitude economy shows robust overall growth, but **regional imbalances remain severe**
2. Significant **spatial spillover effects** exist but remain underutilized
3. Administrative fragmentation and weak cross-regional coordination hinder factor mobility

### Recommendations

- **Gradient-based industrial collaboration**: Strategically distribute major S&T infrastructure; build 5G+ low-altitude base stations and smart air traffic systems; promote "R&D enclave + manufacturing revenue-sharing" models
- **Differentiated policy support**: Increase fiscal incentives and infrastructure investment in central/western regions; streamline flight approval via "negative list" management
- **Talent & technology diffusion**: Establish inter-regional talent exchange programs; extend drone logistics networks to underdeveloped areas
- **Unified industrial ecosystem**: Build a nationally integrated low-altitude industrial system to close the development gap

---

## 5. Repository Structure

### Paper
- `新时代背景下低空经济发展水平测度与区域差异研究.pdf` — Full paper (24 pages): abstract, indicator framework, empirical analysis, conclusions, references

### Data & Code (`数据及其他/`)

```
数据及其他/
├── 低空经济原始数据.xlsx              # Raw panel data: 30 provinces × 12 years
├── 熵权法数据及代码/                   # Entropy Weight Method
│   ├── 熵值法代码.do                   #   Stata: normalization → entropy → weights → scores
│   ├── 初始数据.dta / 宽面板数据.dta
│   ├── 权重.dta / 得分.dta / 熵权结果.dta
│   └── 熵值法结果.xlsx
├── markov代码及数据/                   # Markov & Spatial Markov
│   ├── Markov转移矩阵.py               #   Python: quantile classification → transition counts → probability matrix
│   ├── 空间Markov转移矩阵.py           #   Python: adjacency matrix → spatial lag → conditional transition matrix
│   └── markov.xlsx
├── 梯队分类/                           # Tier Classification
│   ├── 梯队分类.py                     #   Python: qcut 4-tier → labels → export
│   ├── 梯队分类.xlsx
│   └── 省份梯队分类(含排名).xlsx
├── dagum基尼系数15.xlsx                # Dagum Gini decomposition results
└── 核密度图源码.7z                     # MATLAB: Kernel density estimation and plotting
```

### Code Summary

| File | Language | Function |
|------|----------|----------|
| `熵值法代码.do` | Stata | Min-max normalization → entropy → weights → linear-weighted composite scores |
| `Markov转移矩阵.py` | Python | Quartile-based S1–S4 classification → yearly transition counts → row-normalized probability matrix |
| `空间Markov转移矩阵.py` | Python | Manual 30-province adjacency → neighbor modal state → conditional transition matrices |
| `梯队分类.py` | Python | Provincial mean qcut(q=4) → tier labels → Excel export with classification criteria |
| `核密度图源码.7z` | MATLAB | Kernel density estimation and figure generation (national & sub-regional) |
