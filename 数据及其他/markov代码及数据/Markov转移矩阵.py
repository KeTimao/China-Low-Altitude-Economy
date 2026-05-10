import pandas as pd
import numpy as np

# 读取数据并处理列名
df = pd.read_excel("C:/Users/ZXY/Desktop/markov.xlsx", sheet_name="Sheet1", index_col=0)
df.columns = df.columns.astype(str).str.strip()

# 计算分位数
all_data = df.values.flatten()
q1, q2, q3 = np.percentile(all_data, [25, 50, 75])

# 标注等级
def assign_class(x):
    if x > q3: return "S1"
    elif x > q2: return "S2"
    elif x > q1: return "S3"
    else: return "S4"

df_class = df.applymap(assign_class)

# 统计转移次数
transition_counts = pd.DataFrame(
    0, index=["S1", "S2", "S3", "S4"], columns=["S1", "S2", "S3", "S4"]
)

for province in df_class.index:
    years = df_class.columns[1:]
    for year in years:
        prev_year = str(int(year) - 1)
        try:
            prev_state = df_class.loc[province, prev_year]
            curr_state = df_class.loc[province, year]
            transition_counts.loc[prev_state, curr_state] += 1
        except KeyError:
            pass  # 忽略缺失年份

# 计算概率矩阵并添加观测数
transition_matrix = transition_counts.div(transition_counts.sum(axis=1), axis=0).round(4)
transition_matrix["观测数"] = transition_counts.sum(axis=1)  # 添加观测数列

print("马尔可夫转移矩阵（含观测数）：")
print(transition_matrix)