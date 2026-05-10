import pandas as pd
import numpy as np

# -------------------------- 1. 数据读取与预处理 --------------------------
# 读取Excel数据（假设文件路径正确）
df = pd.read_excel("C:/Users/ZXY/Desktop/markov.xlsx", sheet_name="Sheet1", index_col=0)
df.columns = df.columns.astype(str).str.strip()  # 确保列名为字符串且无空格

# -------------------------- 2. 定义等级分位数 --------------------------
all_data = df.values.flatten()
q1, q2, q3 = np.percentile(all_data, [25, 50, 75])


# -------------------------- 3. 标注经济等级 --------------------------
def assign_class(x):
    if x > q3:
        return "S1"
    elif x > q2:
        return "S2"
    elif x > q1:
        return "S3"
    else:
        return "S4"


df_class = df.applymap(assign_class)  # 生成等级矩阵

# -------------------------- 4. 手动定义邻接关系 --------------------------
neighbors = {
    "安徽": ["江苏", "浙江", "江西", "湖北", "河南", "山东"],
    "北京": ["河北", "天津"],
    "福建": ["浙江", "江西", "广东"],
    "甘肃": ["内蒙古", "宁夏", "陕西", "四川", "青海", "新疆"],
    "广东": ["福建", "江西", "湖南", "广西", "海南"],
    "广西": ["广东", "湖南", "贵州", "云南"],
    "贵州": ["四川", "重庆", "湖南", "广西", "云南"],
    "海南": ["广东"],  # 地理上不接壤，但经济关联密切
    "河北": ["北京", "天津", "辽宁", "内蒙古", "山西", "河南", "山东"],
    "河南": ["河北", "山西", "陕西", "湖北", "安徽", "山东"],
    "黑龙江": ["内蒙古", "吉林"],
    "湖北": ["河南", "陕西", "重庆", "湖南", "江西", "安徽"],
    "湖南": ["湖北", "重庆", "贵州", "广西", "广东", "江西"],
    "吉林": ["辽宁", "黑龙江", "内蒙古"],
    "江苏": ["山东", "安徽", "浙江", "上海"],
    "江西": ["浙江", "福建", "广东", "湖南", "湖北", "安徽"],
    "辽宁": ["河北", "内蒙古", "吉林"],
    "内蒙古": ["黑龙江", "吉林", "辽宁", "河北", "山西", "陕西", "宁夏", "甘肃"],
    "宁夏": ["内蒙古", "甘肃", "陕西"],
    "青海": ["甘肃", "新疆", "四川"],
    "山东": ["河北", "河南", "安徽", "江苏"],
    "山西": ["内蒙古", "河北", "河南", "陕西"],
    "陕西": ["内蒙古", "山西", "河南", "湖北", "重庆", "四川", "甘肃", "宁夏"],
    "上海": ["江苏", "浙江"],
    "四川": ["青海", "甘肃", "陕西", "重庆", "贵州", "云南"],
    "天津": ["北京", "河北"],
    "新疆": ["甘肃", "青海"],
    "云南": ["四川", "贵州", "广西"],
    "浙江": ["上海", "江苏", "安徽", "江西", "福建"],
    "重庆": ["四川", "贵州", "湖南", "湖北", "陕西"]
}

# 生成邻接矩阵 (W)
provinces = df_class.index.tolist()
W = pd.DataFrame(0, index=provinces, columns=provinces)
for province in provinces:
    for neighbor in neighbors.get(province, []):
        if neighbor in provinces:
            W.loc[province, neighbor] = 1

# -------------------------- 5. 计算空间滞后状态 --------------------------
spatial_lag = pd.DataFrame(index=df_class.index, columns=df_class.columns)

for province in df_class.index:
    for year in df_class.columns:
        # 获取邻居省份列表
        neighbor_provinces = W[W.loc[province] == 1].index.tolist()
        if not neighbor_provinces:
            spatial_lag.loc[province, year] = None  # 无邻居
            continue

        # 获取邻居省份在该年份的等级
        neighbor_states = df_class.loc[neighbor_provinces, year].dropna().tolist()
        if not neighbor_states:
            spatial_lag.loc[province, year] = None  # 邻居数据缺失
            continue

        # 统计邻居主导状态（众数）
        state_counts = pd.Series(neighbor_states).value_counts()
        spatial_lag.loc[province, year] = state_counts.idxmax()

# -------------------------- 6. 构建空间马尔可夫转移矩阵 --------------------------
# 初始化空间条件转移矩阵字典
spatial_transitions = {
    "Neighbor_S1": pd.DataFrame(0, index=["S1", "S2", "S3", "S4"], columns=["S1", "S2", "S3", "S4"]),
    "Neighbor_S2": pd.DataFrame(0, index=["S1", "S2", "S3", "S4"], columns=["S1", "S2", "S3", "S4"]),
    "Neighbor_S3": pd.DataFrame(0, index=["S1", "S2", "S3", "S4"], columns=["S1", "S2", "S3", "S4"]),
    "Neighbor_S4": pd.DataFrame(0, index=["S1", "S2", "S3", "S4"], columns=["S1", "S2", "S3", "S4"]),
    "No_Neighbor": pd.DataFrame(0, index=["S1", "S2", "S3", "S4"], columns=["S1", "S2", "S3", "S4"])
}

# 遍历所有转移事件，按空间滞后状态分类统计
for province in df_class.index:
    years = df_class.columns[1:]  # 从2013开始
    for year in years:
        prev_year = str(int(year) - 1)
        try:
            prev_state = df_class.loc[province, prev_year]
            curr_state = df_class.loc[province, year]
            lag_state = spatial_lag.loc[province, prev_year]  # 前一年的空间滞后状态

            # 确定分组
            if pd.isna(lag_state):
                key = "No_Neighbor"
            else:
                key = f"Neighbor_{lag_state}"

            # 更新转移计数
            if prev_state in spatial_transitions[key].index and curr_state in spatial_transitions[key].columns:
                spatial_transitions[key].loc[prev_state, curr_state] += 1
        except KeyError as e:
            print(f"跳过错误：省份 '{province}' 年份 {year} 数据异常 - {e}")

# -------------------------- 7. 计算概率矩阵并输出 --------------------------
for key in spatial_transitions:
    df_counts = spatial_transitions[key]
    # 计算概率（保留4位小数）
    df_prob = df_counts.div(df_counts.sum(axis=1), axis=0).round(4)
    # 添加观测数列（整数）
    df_prob["观测数"] = df_counts.sum(axis=1).astype(int)
    spatial_transitions[key] = df_prob

    # 打印结果
    print(f"\n{key} 转移概率矩阵：")
    print(df_prob)

