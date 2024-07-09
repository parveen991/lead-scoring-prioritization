"""
Lead Scoring & Prioritization
Client: A B2B SaaS company
Delivered: July 2024
Fee: $35

Scores 497 raw leads based on engagement signals and profile strength,
then ranks them as Hot / Warm / Cold for the sales team.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# ---------- Load & Clean ----------
df = pd.read_csv('leads_raw.csv')

# Fill missing numeric values (fixed - no inplace)
df['EmailsOpened'] = df['EmailsOpened'].fillna(0)
df['PagesVisited'] = df['PagesVisited'].fillna(0)

# Fill missing City and JobTitle
df['City'] = df['City'].fillna('Unknown')
df['JobTitle'] = df['JobTitle'].replace('', 'Not Specified')

# ---------- Seniority Score ----------
seniority_map = {
    'CEO': 10, 'Founder': 10, 'VP': 9, 'Director': 8, 'Head': 7,
    'Manager': 6, 'Analyst': 4, 'Specialist': 3, 'Coordinator': 3, 'Intern': 1,
    'Not Specified': 2
}
df['SeniorityScore'] = df['JobTitle'].map(seniority_map).fillna(2).astype(int)

# ---------- Engagement Score (max ~50) ----------
df['EngagementScore'] = (
    df['EmailsOpened'] * 3 +
    df['LinksClicked'] * 2 +
    df['PagesVisited'] * 1 +
    df['DownloadedBrochure'] * 5 +
    df['ContactedSupport'] * 6
).astype(int)

# ---------- Recency Score ----------
df['RecencyScore'] = np.where(df['DaysSinceLastActivity'] <= 7, 8,
                        np.where(df['DaysSinceLastActivity'] <= 14, 6,
                        np.where(df['DaysSinceLastActivity'] <= 30, 3, 1)))

# ---------- Fit Score ----------
company_fit = {'1-10': 2, '11-50': 3, '51-200': 5, '201-500': 4, '501-1000': 3, '1000+': 2}
source_fit = {'Website': 4, 'LinkedIn': 3, 'Referral': 5, 'Event': 3, 'Cold Call': 1, 'Google Ads': 2}
df['FitScore'] = df['CompanySize'].map(company_fit).fillna(2).astype(int) + df['LeadSource'].map(source_fit).fillna(2).astype(int)

# ---------- Total Score ----------
df['TotalScore'] = df['SeniorityScore'] + df['EngagementScore'] + df['RecencyScore'] + df['FitScore']

# ---------- Categorize (fixed dtype issue) ----------
def categorize(score):
    if score >= 40:
        return 'Hot'
    elif score >= 25:
        return 'Warm'
    else:
        return 'Cold'

df['Priority'] = df['TotalScore'].apply(categorize)

# ---------- Sort & Save ----------
df_sorted = df.sort_values('TotalScore', ascending=False)
output_cols = ['LeadSource', 'JobTitle', 'CompanySize', 'City',
               'SeniorityScore', 'EngagementScore', 'RecencyScore', 'FitScore',
               'TotalScore', 'Priority']
df_sorted[output_cols].to_csv('leads_scored.csv', index=False)

# ---------- Summary Counts ----------
summary = df['Priority'].value_counts()
print("Leads by Priority:")
for level in ['Hot', 'Warm', 'Cold']:
    print(f"  {level}: {summary.get(level, 0)}")

# ---------- Plot ----------
os.makedirs('plots', exist_ok=True)
colors = ['#d9534f', '#f0ad4e', '#5bc0de']
df['Priority'].value_counts().reindex(['Hot', 'Warm', 'Cold']).plot(
    kind='bar', color=colors, figsize=(7, 4))
plt.title('Lead Priority Distribution')
plt.xlabel('Priority')
plt.ylabel('Number of Leads')
plt.tight_layout()
plt.savefig('plots/priority_distribution.png')
plt.close()

print("Scored leads saved: leads_scored.csv")
print("Chart saved: plots/priority_distribution.png")