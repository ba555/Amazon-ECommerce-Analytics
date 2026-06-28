from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
import pandas as pd

# 1. إعداد المتصفح المخفي (Headless Chrome) لمحاكاة التصفح البشري
options = webdriver.ChromeOptions()
# options.add_argument('--headless') # فك التعليق إذا ما بدك المتصفح يفتح قدامك
options.add_argument('--disable-gpu')
options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# 2. رابط البحث عن لابتوبات في أمازون
url = "https://www.amazon.com/s?k=laptops"
driver.get(url)

# الانتظار لثوانٍ للتأكد من تحميل الصفحة كاملة
time.sleep(5)

products = []

# 3. استخراج عناصر المنتجات (قد تختلف الـ XPaths أو الـ CSS Selectors حسب تحديثات أمازون)
cards = driver.find_elements(By.XPATH, '//div[@data-component-type="s-search-result"]')

for card in cards:
    try:
        title = card.find_element(By.XPATH, './/h2//span').text
        # أمازون يقسم السعر إلى جزء صحيح وجزء من مئة
        price_whole = card.find_element(By.XPATH, './/span[@class="a-price-whole"]').text
        price_fraction = card.find_element(By.XPATH, './/span[@class="a-price-fraction"]').text
        price = f"${price_whole}.{price_fraction}"
    except:
        price = "N/A" # في حال كان المنتج غير متوفر أو بدون سعر ظاهر
        
    if title:
        products.append({"Product Name": title, "Price": price})

# 4. إغلاق المتصفح وتحويل البيانات لـ Pandas DataFrame
driver.quit()

df = pd.DataFrame(products)
print(df.head())

import numpy as np

# 1. التخلص من الصفوف التي لا تحتوي على اسم منتج أو سعر (القيم المفقودة)
df.dropna(subset=['Product Name'], inplace=True)
df['Price'] = df['Price'].replace('N/A', np.nan)

# 2. تنظيف عمود السعر: إزالة علامة الـ $ والفاصلة وتحويله إلى رقم عشري (Float)
df['Cleaned_Price'] = df['Price'].str.replace('$', '', regex=False)
df['Cleaned_Price'] = df['Cleaned_Price'].str.replace(',', '', regex=False)
df['Cleaned_Price'] = pd.to_numeric(df['Cleaned_Price'], errors='coerce')

# 3. استخراج الماركة (Brand) من اسم المنتج (خطوة ذكية للبزنس)
# سنبحث عن أشهر الماركات في الاسم ونضعها في عمود منفصل
brands = ['HP', 'Dell', 'Lenovo', 'Apple', 'ASUS', 'Acer', 'MSI']
def extract_brand(title):
    for brand in brands:
        if brand.lower() in title.lower():
            return brand
    return 'Other'

df['Brand'] = df['Product Name'].apply(extract_brand)

# 4. إظهار الإحصائيات الأساسية للأسعار (المتوسط، أعلى سعر، أقل سعر)
print("--- الإحصائيات الأساسية للأسعار ---")
print(df['Cleaned_Price'].describe())

# 5. حفظ البيانات النظيفة في ملف CSV ليكون جاهزاً للـ Dashboard
df.to_csv('cleaned_amazon_laptops.csv', index=False)
print("\nتم تنظيف البيانات وحفظها بنجاح في ملف cleaned_amazon_laptops.csv!")