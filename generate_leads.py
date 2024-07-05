import pandas as pd
import numpy as np
import random

np.random.seed(7)
n = 497

sources = ['Website', 'LinkedIn', 'Event', 'Referral', 'Cold Call', 'Google Ads']
job_titles = ['Manager', 'Director', 'VP', 'Coordinator', 'Specialist', 'Head', 'Analyst', 'CEO', 'Founder', 'Intern']
company_sizes = ['1-10', '11-50', '51-200', '201-500', '501-1000', '1000+']
cities = ['Mumbai', 'Bangalore', 'Delhi', 'Hyderabad', 'Pune', 'Chennai', 'Kolkata', None]

data = []
for i in range(n):
    source = random.choice(sources)
    title = random.choice(job_titles)
    company = random.choice(company_sizes)
    city = random.choice(cities)
    
    email_opened = random.randint(0, 5)
    links_clicked = random.randint(0, 8)
    pages_visited = random.randint(1, 15)
    brochure = random.choice([0, 0, 0, 1])  # 25% downloaded
    support = random.choice([0, 0, 0, 0, 1])  # 20% contacted support
    days_since_last = random.randint(1, 60)
    
    data.append([source, title, company, city, email_opened, links_clicked, pages_visited, brochure, support, days_since_last])

df = pd.DataFrame(data, columns=[
    'LeadSource', 'JobTitle', 'CompanySize', 'City',
    'EmailsOpened', 'LinksClicked', 'PagesVisited',
    'DownloadedBrochure', 'ContactedSupport', 'DaysSinceLastActivity'
])

# Add some mess
df.loc[np.random.choice(df.index, 8), 'City'] = None
df.loc[np.random.choice(df.index, 4), 'EmailsOpened'] = np.nan
df.loc[np.random.choice(df.index, 3), 'PagesVisited'] = np.nan
df.loc[np.random.choice(df.index, 2), 'JobTitle'] = ''

df = df.sample(frac=1).reset_index(drop=True)

df.to_csv('leads_raw.csv', index=False)
print(f"Generated leads_raw.csv with {len(df)} rows")