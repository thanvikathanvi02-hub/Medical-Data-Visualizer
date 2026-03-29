import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

def draw_cat_plot():
    df = pd.read_csv('medical_examination.csv')
    df['overweight'] = (df['weight'] / (df['height'] / 100) ** 2 > 25).astype(int)
    df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
    df['gluc'] = (df['gluc'] > 1).astype(int)

    df_cat = pd.melt(df, id_vars=['cardio'],
                     value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])

    fig = sns.catplot(data=df_cat, x='variable', hue='value',
                      col='cardio', kind='count').fig
    fig.savefig('catplot.png')
    return fig

def draw_heat_map():
    df = pd.read_csv('medical_examination.csv')
    df['overweight'] = (df['weight'] / (df['height'] / 100) ** 2 > 25).astype(int)

    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    corr = df_heat.corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))

    fig, ax = plt.subplots(figsize=(12, 12))
    sns.heatmap(corr, mask=mask, annot=True, fmt='.1f', ax=ax)
    fig.savefig('heatmap.png')
    return fig