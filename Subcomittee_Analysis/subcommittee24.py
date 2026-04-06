import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import copy
df = pd.read_csv('data/Data - Data.csv')

#Make bar charts for gateway and non-gateway that show each subcommittee's spending

#EWD, AG, CJS, IERA, THUD

categories = ("Gateway Cities", "Non-Gateway Cities")

ewd_df = df[df['Subcommittee'] == 'EWD']
ag_df = df[df['Subcommittee'] == 'AG']
cjs_df = df[df['Subcommittee'] == 'CJS']
iera_df = df[df['Subcommittee'] == 'IERA']
thud_df = df[df['Subcommittee'] == 'THUD']

subcommittee_spendings = {
    'EWD': (ewd_df[ewd_df['Gateway'] == 1]['Amount'].sum(), ewd_df[ewd_df['Gateway'] == 0]['Amount'].sum()),
    'AG' : (ag_df[ag_df['Gateway'] == 1]['Amount'].sum(), ag_df[ag_df['Gateway'] == 0]['Amount'].sum()),
    'CJS': (cjs_df[cjs_df['Gateway'] == 1]['Amount'].sum(), cjs_df[cjs_df['Gateway'] == 0]['Amount'].sum()),
    'IERA': (iera_df[iera_df['Gateway'] == 1]['Amount'].sum(), iera_df[iera_df['Gateway'] == 0]['Amount'].sum()),
    'THUD': (thud_df[thud_df['Gateway'] == 1]['Amount'].sum(), thud_df[thud_df['Gateway'] == 0]['Amount'].sum())
}

subcommittee_count = {
    'EWD': [ewd_df[ewd_df['Gateway'] == 1].shape[0], ewd_df[ewd_df['Gateway'] == 0].shape[0]],
    'AG' : [ag_df[ag_df['Gateway'] == 1].shape[0], ag_df[ag_df['Gateway'] == 0].shape[0]],
    'CJS': [cjs_df[cjs_df['Gateway'] == 1].shape[0], cjs_df[cjs_df['Gateway'] == 0].shape[0]],
    'IERA': [iera_df[iera_df['Gateway'] == 1].shape[0], iera_df[iera_df['Gateway'] == 0].shape[0]],
    'THUD': [thud_df[thud_df['Gateway'] == 1].shape[0], thud_df[thud_df['Gateway'] == 0].shape[0]]
}

x = np.arange(len(categories))
width = 0.15
multiplier = 0
fig, ax = plt.subplots(layout='constrained')
for attribute, measurement in subcommittee_spendings.items():
    offset = width * multiplier
    measurement = [val / 10**6 for val in measurement]
    rects = ax.bar(x + offset, measurement, width, label=attribute)
    ax.bar_label(rects, padding=3, fmt='%.2f')
    multiplier += 1

ax.set_ylabel('Million Dollars (USD)')
ax.set_title('Subcommittee spending in Gateway vs. Non-Gateway')
ax.set_xticks(x + width*2, categories)
ax.legend(loc='upper left', ncols=3)
ax.set_ylim(0, 50)
plt.show()

x = np.arange(len(categories))
width = 0.15
multiplier = 0
fig, ax = plt.subplots(layout='constrained')
for (attribute, measurement) in subcommittee_count.items():
    offset = width * multiplier
    rects = ax.bar(x + offset, measurement, width, label=attribute)
    ax.bar_label(rects, padding=3, fmt='%.0f')
    multiplier += 1

ax.set_ylabel('# Requests')
ax.set_title('Subcommittee Request Count in Gateway vs. Non-Gateway Cities')
ax.set_xticks(x + width*2, categories)
ax.legend(loc='upper left', ncols=3)
ax.set_ylim(0,60)
plt.show()