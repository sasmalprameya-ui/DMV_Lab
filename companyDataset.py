import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv('/mnt/data/company_dataset.csv')


# 1. PIE CHART (Employees vs Members)

if 'employees' in df.columns and 'members' in df.columns:
    totals = [df['employees'].sum(), df['members'].sum()]
    
    plt.figure()
    plt.pie(totals, labels=['Employees', 'Members'], autopct='%1.1f%%')
    plt.title('Employees vs Members')
    plt.show()


# 2. FUNNEL CHART (Rating-wise)

if 'rating' in df.columns:
    rating_counts = df['rating'].value_counts().sort_values(ascending=False)
    
    plt.figure()
    plt.barh(rating_counts.index.astype(str), rating_counts.values)
    plt.title('Funnel Chart (Rating-wise)')
    plt.xlabel('Count')
    plt.ylabel('Rating')
    plt.gca().invert_yaxis()
    plt.show()


# 3. BAR CHART (Company vs Year)

if 'company' in df.columns and 'year' in df.columns:
    bar_data = df.groupby(['company', 'year']).size().unstack(fill_value=0)
    
    bar_data.plot(kind='bar')
    plt.title('Company vs Year')
    plt.xlabel('Company')
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    plt.show()

# 4. LINE CHART (Company vs CType)

if 'company' in df.columns and 'ctype' in df.columns:
    line_data = df.groupby(['company', 'ctype']).size().unstack(fill_value=0)
    
    line_data.T.plot()
    plt.title('Companies vs CType')
    plt.xlabel('CType')
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    plt.show()



# 5. HISTOGRAM (Review Count)

if 'reviewcount' in df.columns:
    plt.figure()
    plt.hist(df['reviewcount'], bins=20)
    plt.title('Review Count Distribution')
    plt.xlabel('Review Count')
    plt.ylabel('Frequency')
    plt.show()