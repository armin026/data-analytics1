# import pandas as pd
# df = pd.read_csv("students.csv")
# # print(df.head())
# # print(df.info())
# # print(df.describe())
# # print(df.isnull().sum())
# #
# # print(df.nunique())
# #--------------------------------------
# # print("average: ",df["score"].mean())
# # print("max score: ",df['score'].max())
# # print("Min score:", df["score"].min())
# #
# # print(df["major"].value_counts())
# #
# # print(df["passed"].value_counts(normalize=True) * 100)
# #
#
#
# avg_by_major = df.groupby("major")["score"].mean().sort_values(ascending=False)
# print(avg_by_major)
#
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.barplot(data=df, x="major", y="score", hue="gender")
# plt.xticks(rotation=45)
# plt.title("Average Score by Major and Gender")
# plt.show()
#
#
# # توزیع نمرات
# sns.histplot(df["score"], bins=10, kde=True)
# plt.title("Score Distribution")
# plt.show()
#
# # تعداد دانشجوها بر اساس رشته
# sns.countplot(data=df, x="major")
# plt.xticks(rotation=45)
# plt.title("Students per Major")
# plt.show()
#
# # مقایسه نمره بین جنسیت‌ها
# sns.boxplot(data=df, x="gender", y="score")
# plt.title("Score by Gender")
# plt.show()
#
#
#
# sns.scatterplot(data=df, x="age", y="score", hue="major")
# plt.title("Score by age")
# plt.show()
#
#
#
# sns.boxplot(x=df["score"])
# plt.title("Outliers in Scores")
# plt.show()
#
#
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# from collections import Counter
#
# # 1️⃣ بارگذاری دیتاست
# df = pd.read_csv("survey_results_public.csv", low_memory=False)
#
# # 2️⃣ بررسی سریع داده‌ها
# print(df.head())
# print(df.info())
# print(df.describe())
#
# # 3️⃣ ستون‌های عددی
# numeric_df = df.select_dtypes(include='number')
# print("Correlation between numeric columns:")
# print(numeric_df.corr())
#
# # 4️⃣ توزیع درآمد (ConvertedCompYearly)
# sns.histplot(df["ConvertedCompYearly"].dropna(), bins=50, kde=True)
# plt.title("Distribution of Annual Compensation")
# plt.show()
#
# # 5️⃣ میانگین درآمد بر اساس شغل اصلی (MainBranch)
# print(df.groupby("MainBranch")["ConvertedCompYearly"].mean())
#
# # 6️⃣ ستون‌های متنی چندمقداری: LanguageHaveWorkedWith
# # جدا کردن زبان‌ها و پیدا کردن پرتکرارترین‌ها
# all_languages = df["LanguageHaveWorkedWith"].dropna().str.split(";").sum()
# print("Top 10 most common languages:")
# print(Counter(all_languages).most_common(10))
#
# # 7️⃣ میانگین درآمد بر اساس زبان برنامه‌نویسی
# df_exploded = df.assign(Language=df["LanguageHaveWorkedWith"].str.split(";")).explode("Language")
# avg_income_by_language = df_exploded.groupby("Language")["ConvertedCompYearly"].mean().sort_values(ascending=False)
# print(avg_income_by_language.head(10))
#
# # 8️⃣ میانگین سال تجربه حرفه‌ای (YearsCodePro) بر اساس رشته (MainBranch)
# sns.boxplot(data=df, x="MainBranch", y="YearsCodePro")
# plt.xticks(rotation=45)
# plt.title("Years of Professional Coding by Main Branch")
# plt.s
import pandas as pd

# تنظیمات pandas برای نمایش کامل داده‌ها
pd.set_option('display.max_rows', 500)      # تا ۵۰۰ ردیف
pd.set_option('display.max_columns', None)  # نمایش تمام ستون‌ها
pd.set_option('display.width', 2000)        # جلوگیری از شکستن خطوط
pd.set_option('display.max_colwidth', None) # نمایش کامل محتوای هر سلول

# خواندن فایل (فرض بر اینکه در همان مسیر پروژه است)
df = pd.read_csv("survey_results_public.csv", low_memory=False)

# # چاپ ۵۰۰ ردیف اول
# print(df.head(500))
print(df.shape)      # تعداد ردیف و ستون‌ها
print(df.info())     # نوع داده‌ها و NaNها
print(df.describe())
print(df['Country'].value_counts().head(10))
print(df['MainBranch'].value_counts())
print(df['WorkExp'].describe())
import matplotlib.pyplot as plt
import seaborn as sns

# فقط ستون‌های مورد نیاز رو انتخاب می‌کنیم
df_plot = df[['WorkExp', 'ConvertedCompYearly']].dropna()

# حذف مقادیر پرت (حقوق‌های خیلی زیاد)
df_plot = df_plot[df_plot['ConvertedCompYearly'] < 500000]

plt.figure(figsize=(10,6))
sns.scatterplot(data=df_plot, x='WorkExp', y='ConvertedCompYearly', color='purple', alpha=0.6)

plt.title("Relationship between Work Experience and Annual Salary", fontsize=14)
plt.xlabel("Years of Experience")
plt.ylabel("Salary (USD)")
plt.grid(True, linestyle='--', alpha=0.4)
plt.show()

# فقط ستون‌های مورد نیاز
df_country = df[['Country', 'ConvertedCompYearly']].dropna()

# حذف مقادیر پرت (حقوق‌های غیرواقعی)
df_country = df_country[df_country['ConvertedCompYearly'] < 500000]

# محاسبه میانگین حقوق بر اساس کشور
avg_salary_by_country = (
    df_country.groupby('Country')['ConvertedCompYearly']
    .mean()
    .sort_values(ascending=False)
    .head(15)  # فقط ۱۵ کشور برتر
)

# رسم نمودار
plt.figure(figsize=(12,6))
sns.barplot(x=avg_salary_by_country.values, y=avg_salary_by_country.index, palette='viridis')

plt.title("Average Developer Salary by Country", fontsize=14)
plt.xlabel("Average Salary (USD)")
plt.ylabel("Country")
plt.grid(True, linestyle='--', alpha=0.3)
plt.show()
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# انتخاب ستون زبان و درآمد
df_lang = df[['LanguageHaveWorkedWith', 'ConvertedCompYearly']].dropna()

# حذف مقادیر پرت (حقوق‌های غیرواقعی)
df_lang = df_lang[df_lang['ConvertedCompYearly'] < 500000]

# جدا کردن زبان‌ها (explode برای چندزبانه‌ها)
df_lang = df_lang.assign(Language=df_lang['LanguageHaveWorkedWith'].str.split(';')).explode('Language')

# حذف فاصله‌های اضافی
df_lang['Language'] = df_lang['Language'].str.strip()

# میانگین حقوق برای همه‌ی زبان‌ها
avg_salary_by_lang = (
    df_lang.groupby('Language')['ConvertedCompYearly']
    .mean()
    .sort_values(ascending=False)
)

# چاپ همه زبان‌ها و میانگین حقوقشون
print(avg_salary_by_lang)

# رسم نمودار بزرگ‌تر برای همه زبان‌ها
plt.figure(figsize=(10, len(avg_salary_by_lang) / 2))  # ارتفاع متناسب با تعداد زبان‌ها
sns.barplot(
    x=avg_salary_by_lang.values,
    y=avg_salary_by_lang.index,
    palette="cubehelix"
)
plt.title("Average Annual Salary by Programming Language", fontsize=14)
plt.xlabel("Average Salary (USD)")
plt.ylabel("Programming Language")
plt.grid(True, linestyle="--", alpha=0.3)
plt.tight_layout()
plt.show()
