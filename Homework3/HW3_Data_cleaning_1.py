import pandas as pd
import re
import numpy as np

df1=pd.read_csv(r"D:\Python_Py4Econ\clone_python_course_py4econ\3_Data_cleaning\input\old_data\daily_2503_4.csv") 
df2=pd.read_csv(r"D:\Python_Py4Econ\clone_python_course_py4econ\3_Data_cleaning\input\old_data\daily_2505.csv")
df3=pd.read_csv(r"D:\Python_Py4Econ\clone_python_course_py4econ\3_Data_cleaning\input\old_data\daily_2506.csv")
df4=pd.read_csv(r"D:\Python_Py4Econ\clone_python_course_py4econ\3_Data_cleaning\input\old_data\daily_2512.csv")
df5=pd.read_csv(r"D:\Python_Py4Econ\clone_python_course_py4econ\3_Data_cleaning\input\old_data\daily_2602.csv")
df6=pd.read_csv(r"D:\Python_Py4Econ\clone_python_course_py4econ\3_Data_cleaning\input\old_data\daily_2606.csv")
df7=pd.read_csv(r"D:\Python_Py4Econ\clone_python_course_py4econ\3_Data_cleaning\input\daily_2607.csv")
df8=pd.read_csv(r"D:\Python_Py4Econ\clone_python_course_py4econ\3_Data_cleaning\input\daily_2608.csv")
df9=pd.read_csv(r"D:\Python_Py4Econ\clone_python_course_py4econ\3_Data_cleaning\input\daily_2609.csv")

df1.head() 
df2.head() 
df3.head() 
df4.head() 
df5.head() 
df6.head() 
df7.head() 
df8.head() 
df9.head() 


df1[df1.columns] #37391 rows x 27 columns
df2[df2.columns] #41224 rows x 26 columns
df3[df3.columns] #44475 rows x 27 columns
df4[df4.columns] #91227 rows x 27 columns
df5[df5.columns] #20324 rows x 27 columns
df6[df6.columns] #127021 rows x 27 columns
df7[df7.columns] #157538 rows x 26 column
df8[df8.columns] #131898 rows x 26 columns
df9[df9.columns] #4145 rows x 26 columns

df1.columns
df2.columns



#1. 1 Combine the files with pd.concat. The combined columns are stored in df
df = pd.concat([df1, df2, df3, df4, df5, df6, df7, df8, df9], ignore_index=True) #ignore_index=True tells to assign fresh row numbers (0, 1, 2, ...)
print(df)

df.columns

#1. 2. Rename the columns
df.rename(columns=
          {'Title': 'title', 
            'Price': 'price', 
            'Date': 'date_ad', 
            'Time': 'time_ad',  
            'id': 'ad_id', 
            'room': 'room_num',
            'loc': 'location_1',
            'message': 'ad_text', 
            'Шал: ': 'floor_type', 
            'Тагт:': 'balcony', 
            'Ашиглалтанд орсон он:': 'date_op',
            'Гараж:': 'garage',
            'Цонх:': 'window_type', 
            'Барилгын давхар:': 'floor_num', 
            'Хаалга:': 'door_type', 
            'Талбай:': 'size',
            'Хэдэн давхарт:': 'floor_at',
            'Төлбөрийн нөхцөл:': 'payment_type', 
            'Цонхны тоо:': 'window_num', 
            'Барилгын явц:': 'progress_cons',
            'Цахилгаан шаттай эсэх:': 'elevator', 
            'location:': 'location_2', 
            'Код:': 'code'
            }, inplace=True)

df.columns

#1. 3. Count NA-Values
df.isna().sum()

#1. 4. Count duplicated rows in date_ad, time_ad and ad_id. if duplicated remove duplicated rows and keep='first'
df.duplicated(subset=['date_ad','time_ad', 'ad_id'],keep='first').value_counts()
#True     435546
#False    219697

df.drop_duplicates(subset=['date_ad','time_ad', 'ad_id'], keep='first', inplace=True) #dropping duplicated rows considering columns 'date_ad','time_ad', 'ad_id'
df.reset_index()

#1. 5. Clean the outliers in price and size columns
df.drop_duplicates(subset=['price','title'], keep='first', inplace=True) #dropping duplicated rows considering columns 'price','title' due to too many rows
df=df.reset_index()

len(df['size'].unique())

#df['area'] = df['size'].apply(lambda x: re.findall(r'\d+\.\d+', str(x))[0]).astype(float) it does not work because there are NaN cells in size and price columns
#df['price_cl'] = df['price'].apply(lambda x: re.findall(r'[\d\.]+', str(x)))

def extract_price(Zelle):    #ene function-r regex-r tseverlesen utguudiig price_cl bolon area baganudad onoono
    if pd.isna(Zelle):
        return np.nan

    match = re.findall(r'[\d\.\d]+', str(Zelle))

    if match:
        return match[0]
    else:
        return np.nan

df['price_cl'] = df['price'].apply(extract_price).astype(float) # regex-r onooson utguudiig shineer uusgesen price_cl baganad bichij ugnu

df['area'] = df['size'].apply(extract_price).astype(float) # regex-r onooson utguudiig shineer uusgesen area baganad bichij ugnu

mask = (df['price'].str.contains(r'бум', na=False)) & (df['price_cl'] < 10).astype(float)
df.loc[mask, 'price_cl'] = df.loc[mask,'price_cl']*1000  #price baganad 'бум' expression orson ontsgoi utguudiig haij price_cl-iin utgiin 1000r urjuulne

#area bagana utgagui baigaa tohioldold title baganaas мк|м2|m2|mk2-tai text-uudiig haij area baganad toon utgiig bichne
mask_area = (df['title'].str.contains(r'мк|м2|m2|mk2', na=False) & df['area'].isna())

df.loc[mask_area, 'area'] = (
    df.loc[mask_area, 'title']
    .str.extract(r'([\d.]+)\s*(?:мк|м2|m2|mk2)', expand=False)
    .astype(float)
)

#20m2-s baga bolon 500 m2-s ih utga buhii muruudiig ustgana
area_bins = [0,20,80,100,200,500,np.inf]
df['area_bin'] = pd.cut(df['area'], bins=area_bins, labels=['0-20','20-80','80-100','100-200','200-500','500+'])
df[['area','area_bin']]
df['area_bin'].value_counts()

df=df[(df['area']>=20) & (df['area']<500)]

#price_cl baganad 3 NaN nud baigaa tul tedniig ustgaw. Ene olon mur datanuudad 3 mur arilgahad uurchlult usehgui gej uzew
df = df.dropna(subset=['price_cl'])

#1. 6. Calculate price/m2

df['price/m2']=(df['price_cl']/df['area']).round(2)

#m2 n 1 say tugrugnuus baga unelgeetei bair baihgui gej uzeed 1.0/m2 buhii baganuudiig ustgalaa

df= df[(df['price/m2']>1)]

#1. 7. Create mylocation column

df['mylocation'] = (
    df['location_1']
    .str.extract(
        r'(Баянгол|Баянзүрх|Сүхбаатар|Сонгинохайрхан|Хан-Уул|Чингэлтэй|Налайх)',
        expand=False
    )
    .fillna('Province')
)


print(df)


#2. 1. Calculate the mean of each month


# Step 1. Generate monthly bin boundaries
date_bins = pd.date_range(
    start='2025-03-01',
    end='2026-10-01',
    freq='MS')

# Step 2. Clean date_ad and convert it to datetime
df['date_ad'] = pd.to_datetime(
    df['date_ad'].replace('Date', np.nan),
    errors='coerce')

# 3. Step 3. Generate monthly labels
date_labels = ['March 2025','April 2025','May 2025', 'June 2025','July 2025','August 2025','September 2025', 'October 2025', 'November 2025', 'December 2025', 'January 2026', 'February 2026', 'March 2026', 'April 2026', 'May 2026', 'June 2026', 'July 2026', 'August 2026', 'September 2026']

# Step 4. Assign dates to monthly bins
df['date_bin'] = pd.cut(
    df['date_ad'],
    bins=date_bins,
    labels=date_labels,
    right=False)

# Step 5. Display results
print(df[['date_ad', 'date_bin']])

# Step 6. Count observations in each bin
print(df['date_bin'].value_counts().sort_index())

#calculating median for each month
print('Monhly medians are: ', df.groupby('date_bin')['price/m2'].median())


#2. 2. Display median value for price/m2 for each location

print('Monthly medians for each location are: ' + '\n', df.groupby(['date_bin','mylocation'])['price/m2'].median())

#2. 3. Calculate the change of the median ürice/m2 of the last month for each location

df_september_2026 = df[df['date_bin'] == 'September 2026'].copy()
df_september_2026.groupby('mylocation')['price/m2'].agg(['mean','median','max','min'])
