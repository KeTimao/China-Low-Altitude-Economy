import pandas as pd

# 读取数据
df = pd.read_excel('C:/Users/ZXY/Desktop/lae/梯队分类.xlsx', sheet_name='Sheet1')

# 计算每个省份的平均值
province_avg = df.groupby('省份')['低空经济'].mean().reset_index()

# 使用分位数划分4个梯队
province_avg['梯队'] = pd.qcut(
    province_avg['低空经济'],
    q=4,
    labels=['第四梯队', '第三梯队', '第二梯队', '第一梯队']
)

# 获取分位数临界值
quantiles = province_avg['低空经济'].quantile([0.25, 0.5, 0.75])

# 将分档结果合并回原始数据
df = pd.merge(df, province_avg[['省份', '梯队']], on='省份', how='left')

# 显示更明确的临界值提示
print("分类依据临界值：")
print(f"第一梯队临界值 > {quantiles[0.75]:.4f}")
print(f"第二梯队临界值 > {quantiles[0.5]:.4f} 且 ≤ {quantiles[0.75]:.4f}")
print(f"第三梯队临界值 > {quantiles[0.25]:.4f} 且 ≤ {quantiles[0.5]:.4f}")
print(f"第四梯队临界值 ≤ {quantiles[0.25]:.4f}\n")

# 显示各省梯队分布
print("各省梯队分布：")
print(province_avg.groupby('梯队')['省份'].apply(list))

# 保存结果时添加临界值说明
with pd.ExcelWriter('省份梯队分类(基于平均值).xlsx') as writer:
    # 保存主数据
    df.sort_values(by=['梯队', '省份', '年份'], ascending=[False, True, True]).to_excel(
        writer,
        sheet_name='分类结果',
        index=False
    )

    # 添加临界值说明页
    summary_df = pd.DataFrame({
        '分类依据': [
            f'第一梯队 > {quantiles[0.75]:.4f}',
            f'第二梯队 {quantiles[0.5]:.4f} < x ≤ {quantiles[0.75]:.4f}',
            f'第三梯队 {quantiles[0.25]:.4f} < x ≤ {quantiles[0.5]:.4f}',
            f'第四梯队 ≤ {quantiles[0.25]:.4f}'
        ]
    })
    summary_df.to_excel(writer, sheet_name='分类标准', index=False)