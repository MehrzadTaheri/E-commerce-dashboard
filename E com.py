# -*- coding: utf-8 -*-
"""
Created on Mon Nov 23 13:49:53 2026

BIG DATA FINAL PROJECT BY MEHRZAD TAHERI AND ALI MOHAMMADNAZAR
"""

import pandas as pd
import numpy as np
import seaborn as sns
import plotly.express as px
import plotly.io as pio
import matplotlib.pyplot as plt
import streamlit as st
#from streamlit_dynamic_filters import DynamicFilters
pio.renderers.default='browser'

# we put # before .show() command to stop runing them everytime with dashboard

#loading and rename data
df=pd.read_excel('E Commerce Dataset.xlsx',header=0)

#Data Frame in Glance
df.info()
statistic=df.describe()
df.isnull().any()
df.isna().sum()



#data cleaning
#Correct types of Variables
df["HourSpendOnApp"].astype("string")
df["Churn"].astype("string")

#check data distribution and extrime and outliers values
histTenure=px.histogram(df,x='Tenure')
#histTenure.show()
percentileTensure=np.nanpercentile(df["Tenure"],[25,50,75]) 
print(percentileTensure)
# spot outliers
q1 = np.nanpercentile(df["Tenure"], 25) 
q3 = np.nanpercentile(df["Tenure"], 75) 
iqr = q3 - q1
print(iqr)
lowerOutlier = q1 - 1.5 * iqr              
upperOutlier = q3 + 1.5 * iqr            
print(q1, q3, iqr, lowerOutlier, upperOutlier)

outliers = df[df["Tenure"] > upperOutlier]
for i in df.index:
    if df.loc[i, 'Tenure'] > upperOutlier:
        df.loc[i, 'Tenure'] = upperOutlier
histTenure=px.histogram(df,x='Tenure')
#histTenure.show()

historder=px.histogram(df,x='OrderAmountHikeFromlastYear')
#historder.show()
histcoupon=px.histogram(df,x='CouponUsed')
#histcoupon.show()
histOrderCount=px.histogram(df,x='OrderCount')
#histOrderCount.show()
histDaySinceLastOrder=px.histogram(df,x='DaySinceLastOrder')
#histDaySinceLastOrder.show()


histWarehouseToHome=px.histogram(df,x='WarehouseToHome')
#histWarehouseToHome.show()
percentileWarehouseToHome=np.nanpercentile(df["WarehouseToHome"],[25,50,75]) 
print(percentileWarehouseToHome)

q1WTH = np.nanpercentile(df["WarehouseToHome"], 25) 
q3WTH = np.nanpercentile(df["WarehouseToHome"], 75) 
iqrWTH = q3WTH - q1WTH
print(iqrWTH)
lowerOutlierWTH = q1WTH - 1.5 * iqrWTH              
upperOutlierWTH = q3WTH + 1.5 * iqrWTH            
print(q1WTH, q3WTH, iqrWTH, lowerOutlierWTH, upperOutlierWTH)

outliersWTH = df[df["WarehouseToHome"] > upperOutlierWTH]
for i in df.index:
    if df.loc[i, 'WarehouseToHome'] > upperOutlierWTH:
        df.loc[i, 'WarehouseToHome'] = upperOutlierWTH
histWarehouseToHome=px.histogram(df,x='WarehouseToHome')
#histWarehouseToHome.show()


histHourSpendOnApp=px.histogram(df,x='HourSpendOnApp')
#histHourSpendOnApp.show()



#fill the NAN values with data frame statistics values

df['OrderAmountHikeFromlastYear'] = df['OrderAmountHikeFromlastYear'].fillna(df['OrderAmountHikeFromlastYear'].median())
df['CouponUsed'] = df['CouponUsed'].fillna(df['CouponUsed'].median())
df['OrderCount'] = df['OrderCount'].fillna(df['OrderCount'].median())
df['DaySinceLastOrder'] = df['DaySinceLastOrder'].fillna(df['DaySinceLastOrder'].median())
df['WarehouseToHome'] = df['WarehouseToHome'].fillna(df['WarehouseToHome'].median())
# fill the non value in Tenure with mean and round the mean
df["Tenure"]= df["Tenure"].fillna(df["Tenure"].mean().round()).astype("int")
#fill non-numerical values with mode
df["HourSpendOnApp"]= df["HourSpendOnApp"].fillna(df["HourSpendOnApp"].mode()[0])

df.isna().sum()


# Replace dublicated values
df['PreferredLoginDevice']= df['PreferredLoginDevice'].replace(["Phone","Mobile phone"],"Mobile Phone")
df['PreferedOrderCat']= df['PreferedOrderCat'].replace(['Mobile', 'Mobile phone'], 'Mobile Phone')
df['PreferredPaymentMode']=df['PreferredPaymentMode'].replace(["CC","COD"],["Credit Card","Cash on Delivery"])

# Creating new columns with bins and labels  for usagelevel and satisfactionlevel for next steps

df['UsageLevel'] = pd.cut(df['HourSpendOnApp'],bins=[-0.1, 1.5, 3.5, 5.5],labels=['Low (0-1h)', 'Standard (2-3h)', 'High (4-5h)'])
df['SatisfactionLevel'] = pd.cut(df['SatisfactionScore'],bins=[0, 2, 3, 5],labels=['Low (1-2)', 'Neutral (3)', 'High (4-5)'])
df['CashbackAmountBin'] = pd.cut(df['CashbackAmount'],bins=[0, 50, 100, 150, 200, 250, 300, df['CashbackAmount'].max()],labels=['0-50','50-100','100-150', '150-200', '200-250', '250-300', '300+'],include_lowest=True)

#Categorising Customers: Regular, Good, At Risk
df['CustomerCategory'] = 'Regular'
Good_customer = df.query("UsageLevel == 'High (4-5h)' and SatisfactionLevel == 'High (4-5)' and DaySinceLastOrder < 4 and Tenure > 3").index
df.loc[Good_customer, 'CustomerCategory'] = 'Good Customer'

at_risk = df.query("CustomerCategory != 'Good Customer' and Tenure > 3 and (DaySinceLastOrder > 7 or Complain == 1)").index
df.loc[at_risk, 'CustomerCategory'] = 'At-Risk'

df.to_excel('final_dataframe.xlsx', index=False)

#Discriptive Statistics plots
#pie charts for nominal variables: Costumers based on their Order categoris and gender
cat_order_counts = df['PreferedOrderCat'].value_counts()
cat_pie = px.pie(values=cat_order_counts.values,names=cat_order_counts.index,title='Customer Distribution by Preferred Order Category',color_discrete_sequence=px.colors.qualitative.Pastel)
#cat_pie.show()

gender_counts = df['Gender'].value_counts()
Gender_pie = px.pie(values=gender_counts.values,names=gender_counts.index,title='Customer Distribution by Gender',color_discrete_sequence=px.colors.qualitative.Pastel)
#Gender_pie.show()

##bar chart for their frequency based on preferd devices
device_counts = (df['PreferredLoginDevice'].value_counts(normalize=True) * 100).round(1)
Device_bar = px.bar(x=device_counts.index,y=device_counts.values,text=device_counts.values,color=device_counts.index,title='Customer Distribution by Preferred Login Device',labels={'x': 'Preferred Login Device','y': 'Percentage (%)'},color_discrete_sequence=px.colors.qualitative.Pastel)
#Device_bar.show()

#histogram tenure
Tenure_Hist= px.histogram(df,x='Tenure',nbins=30,title='Distribution of Customer Tenure',labels={'Tenure': 'Tenure (Months)'},color_discrete_sequence=['teal'])
#Tenure_Hist.show()

#box plot cashback dar 3 dasteie moshtari
Cashback_Box= px.box(df,x='CustomerCategory',y='CashbackAmount',color='CustomerCategory',title='Cashback Amount Distribution Across Customer Segments (Box Plot)',labels={'CustomerCategory': 'Customer Segment','CashbackAmount': 'Cashback Amount'},color_discrete_map={'Good Customer': 'teal','Regular': '#636EFA','At-Risk': 'salmon'},color_discrete_sequence=px.colors.qualitative.Pastel)
#Cashback_Box.show()


#Variables Comparison for interpretation
#customer tenure vs. churn
avg_tenure = df.groupby('Churn')['Tenure'].mean().reset_index()

fig = px.bar(avg_tenure,x='Churn',y='Tenure',title='Average Tenure by Churn',labels={'Churn': 'Churn (0 = Retained, 1 = Churned)', 'Tenure': 'Average Tenure (Months)'},text_auto='.2f',color_discrete_sequence=px.colors.qualitative.Pastel)
fig.update_xaxes(type='category')
#fig.show()

##the number of hours spent on the app influence vs. churn rate
hours_churn_rate = (df.groupby('HourSpendOnApp')['Churn'].mean() * 100).reset_index()
fig1 = px.bar(hours_churn_rate,x='HourSpendOnApp',y='Churn',title='Churn Rate by Hours Spent On App',labels={'HourSpendOnApp': 'Hours Spent On App','Churn': 'Churn Rate (%)'},text_auto='.2f',color_discrete_sequence=px.colors.qualitative.Pastel)
#fig1.show()
# the time that customers spend on the app does not necessarily mean more loyality.

#Churn rate vs. satisfaction
churn_by_sat = (df.groupby('SatisfactionScore')['Churn'].mean() * 100).round(1).reset_index()
fig2 = px.bar(churn_by_sat,x='SatisfactionScore',y='Churn',text='Churn',title='Churn Rate (%) by Satisfaction Score',labels={'SatisfactionScore': 'Satisfaction Score (1 to 5)','Churn': 'Churn Rate (%)'},color_discrete_sequence=['coral'])
#fig2.show()
#churn rises with satisfaction, from about 11.5% at score 1 to about 23.8% at score 5.

# customer complain vs. churn rate
complaint_churn_rate = pd.crosstab(df['Complain'], df['Churn'], normalize='index') * 100
complaint_churn_rate = complaint_churn_rate.round(2)
complaint_churn_rate.index = ['No Complaint', 'Complaint']
complaint_churn_rate.columns = ['Not Churned', 'Churned']
df_plot = complaint_churn_rate.reset_index().melt(id_vars='index',var_name='Churn Status',value_name='Percentage')
fig3 = px.bar(df_plot,x='index',y='Percentage',color='Churn Status',barmode='group',  text='Percentage',title='Churn Rate by Customers Complaints',labels={'index': 'Complained','Percentage': 'Percentage (%)','Churn Status': 'Churn'},color_discrete_map={'Not Churned': 'teal','Churned': 'salmon'})
#fig3.show()
# who had complains had 3 times more churn rate.

#cashbach vs. churn 

cashback_churn_rate=pd.crosstab(df['CashbackAmountBin'],df['Churn'],normalize='index')*100
cashback_churn_rate=cashback_churn_rate.round(2)
cashback_churn_rate.columns = ['Not Churned', 'Churned']
fig4 = px.bar(cashback_churn_rate,x=cashback_churn_rate.index,y=['Not Churned', 'Churned'], barmode='group',title='Churn Rate by Cashback Amount Bin',labels={'x': 'Cashback Amount Range','value': 'Percentage (%)','variable': 'Churn'},color_discrete_map={'Not Churned': 'teal','Churned': 'salmon'})
#fig4.show()

# (satisfaction level & hours levels) vs. churn rate
heatmap_churn = pd.crosstab(index=df['UsageLevel'],columns=df['SatisfactionLevel'],values=df['Churn'],aggfunc='mean') * 100
heatmap_churn = heatmap_churn.round(2)
heat_map= sns.heatmap(heatmap_churn,annot=True,fmt='.2f',cmap='Reds',linewidths=1,linecolor='white',cbar_kws={'label': 'Churn Rate (%)'})
heat_map.figure


#churn rate: good customers vs. regular
category_churn_rate = pd.crosstab(df['CustomerCategory'], df['Churn'], normalize='index') * 100
category_churn_rate = category_churn_rate.round(2)
category_churn_rate.columns = ['Not Churned', 'Churned']
fig5 = px.bar(category_churn_rate,x=category_churn_rate.index,y=['Not Churned', 'Churned'], barmode='group',title='Churn Rate: Good Customer vs. Regular',labels={'x': 'Customer Category','value': 'Percentage (%)','variable': 'Churn Status'},color_discrete_map={'Not Churned': 'teal','Churned': 'salmon'})
#fig5.show()



#Customers Pie chart: % in their categories
cat_counts = df['CustomerCategory'].value_counts()
fig6 = px.pie(values=cat_counts.values,names=cat_counts.index,title='Customer Distribution Across Segments',color=cat_counts.index,color_discrete_map={'Good Customer': 'teal','Regular': '#636EFA','At-Risk': 'salmon'},)
#fig6.show()

# Cpmparing mean of cashback in different customers categories
mean_cashback = df.groupby('CustomerCategory')['CashbackAmount'].mean().round(2)
print(mean_cashback)

fig7 = px.bar(mean_cashback,x=mean_cashback.index,y='CashbackAmount',text='CashbackAmount',color=mean_cashback.index,title='Average Cashback Amount Across 3 Customer Segments',labels={'x': 'Customer Category','CashbackAmount': 'Average Cashback Amount'},color_discrete_sequence=px.colors.qualitative.Pastel)
#fig7.show()

# violon chart for cashback in different categories of customers
cashback_cat_viol= px.violin(df,x='CustomerCategory',y='CashbackAmount',color='CustomerCategory',box=True,points=False,title='Cashback Amount Distribution by Customer Segment (Violin Plot)',labels={'CustomerCategory': 'Customer Segment','CashbackAmount': 'Cashback Amount'},color_discrete_map={'Good Customer': 'teal','Regular': '#636EFA','At-Risk': 'salmon'})
#cashback_cat_viol.show()


#Comparition mean of coupn cashback and order number in 3 different customer types
promotion = (df.groupby('CustomerCategory')[['CouponUsed', 'CashbackAmount', 'OrderCount']].mean().round(2))
promotion['Coupon_per_Order'] = (promotion['CouponUsed'] / promotion['OrderCount']).round(2)
print(promotion)
fig8 = px.bar(promotion,x=promotion.index,y=['CouponUsed', 'Coupon_per_Order'],barmode='group',title='Average Coupons Used vs. Coupons per Order Across Segments',labels={'x': 'Customer Category','value': 'Average Value','variable': 'Metric'},color_discrete_map={'CouponUsed': 'teal','Coupon_per_Order': 'salmon'})
#fig8.show()
#coupon does not make loyalty

#Trend of churn rate (%) across customer tenure (months)
# Tenure values with fewer than 10 customers are excluded from the chart, as their churn rates are unreliable
tenure_trend = (df.groupby('Tenure').agg(Churn_Rate=('Churn', lambda x: round(x.mean() * 100, 2)),Avg_Cashback=('CashbackAmount', lambda x: round(x.mean(), 2)),Customer_Count=('Churn', 'count')).reset_index())
tenure_trend_clean = tenure_trend[tenure_trend['Customer_Count'] >= 10]
Trend1= px.line(tenure_trend_clean[tenure_trend_clean['Tenure'] < 22],x='Tenure',y='Churn_Rate',markers=True,title='Churn Rate (%) Trend Across Customer Tenure',labels={'Tenure': 'Tenure (Months)','Churn_Rate': 'Churn Rate (%)'})
#The chart is limited to tenures below 22 months for readability
#Trend1.show()


#data visualization as a dashbord
st.set_page_config(page_title="E-Commerce Customer Analysis", layout="wide")

#SIDE BAR
st.sidebar.title("Content")

pages = [
    "Project description",
    "1st Result",
    "2nd Result",
    "3rd Result",
    "4th Result",
    "Heatmap Analysis",
    "Dashboard"
]

page = st.sidebar.radio("Go to page :", pages)

# PAGE 0: PROJECT DESCRIPTION
if page == pages[0]:
    st.write("# Project description")
    st.write("## E-Commerce Customer Churn & Retention Analysis")
    st.write("### Present your general smart problem")
    st.markdown("""
    This project analyzes an e-commerce customer dataset to understand customer profiles, 
    identify the primary drivers of customer churn, and evaluate the effectiveness of promotional 
    incentives (Cashback and Coupons) across three behavioral segments: **Good Customer**, **Regular**, and **At-Risk**.
    """)

    col_left, col_center, col_right = st.columns([1, 2, 1])
    with col_center:
        st.image("1.jpg", use_container_width=True)

    if st.checkbox("Display dataframe"):
        st.dataframe(df.head())

    if st.checkbox("Display variables' names"):
        display = list(df.columns.values)
        st.write(display)

# PAGE 1: CUSTOMER PROFILE & SEGMENTS
elif page == pages[1]:
    st.write("### 1st Result: Customer Profile & Segmentation")

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(cat_pie, use_container_width=True)
    with col2:
        st.plotly_chart(Gender_pie, use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(Device_bar, use_container_width=True)
    with col4:
        st.plotly_chart(Tenure_Hist, use_container_width=True)

    col5, col6 = st.columns([3, 2])
    with col5:
        st.plotly_chart(fig6, use_container_width=True)
    with col6:
        st.image("cat.jpg", use_container_width=True)

    st.markdown("""
    * **1. Analysis:** Mobile Phone accounts for the majority of logins (~71%) and is one of the top preferred order categories alongside Laptop & Accessory. Customer tenure is heavily right-skewed with a high concentration in the early months, while the majority of the customer base falls into the **Regular** segment, followed by **At-Risk** and a smaller **Good Customer** group.
    * **2. Interpretation:** The platform is heavily mobile-driven, and most users are either new customers (Tenure ≤ 3 months) or showing signs of disengagement (complaints or >7 days since last order) rather than maintaining consistent, high-satisfaction engagement.
    * **3. Recommendations:** Prioritize mobile app UX optimization and build a structured 90-day onboarding journey to move newly acquired **Regular** customers into the **Good Customer** segment before churn risks emerge.
    """)

# PAGE 2: CHURN DRIVERS 
elif page == pages[2]:
    st.write("### 2nd Result: Churn Drivers Analysis")

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.plotly_chart(fig3, use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(fig1, use_container_width=True)
    with col4:
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("""
    * **1. Analysis:** Churned customers have a significantly lower average tenure than retained customers. Customers who filed a complaint show a drastically higher churn rate (~31.7%) compared to those without complaints (~10.9%). Conversely, churn rates remain nearly flat across different hours spent on the app, and unexpectedly rise even among higher satisfaction scores.
    * **2. Interpretation:** Early-stage attrition and unresolved customer complaints are the strongest predictors of churn. Spending more hours in the app does not guarantee loyalty (quality of experience matters more than duration), and high satisfaction scores alone do not insulate users from leaving if friction occurs.
    * **3. Recommendations:** Implement an immediate post-complaint recovery workflow (proactive support follow-ups within 24 hours) and focus retention interventions on the first 3 months of customer tenure rather than trying to artificially increase app screen time.
    """)

# PAGE 3: SEGMENTATION & TENURE TREND 
elif page == pages[3]:
    st.write("### 3rd Result: Segment Churn & Tenure Trend")

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(fig5, use_container_width=True)
    with col2:
        st.plotly_chart(Trend1, use_container_width=True)

    st.markdown("""
    * **1. Analysis:** The **At-Risk** segment exhibits the highest churn proportion across customer categories, whereas **Good Customers** maintain near-zero churn. Meanwhile, the tenure trend line (months 0–21) confirms that churn peaks sharply at Month 0–1 before stabilizing at significantly lower levels.
    * **2. Interpretation:** Behavioral segmentation effectively isolates high-risk users from loyal advocates. Once a customer survives the initial onboarding window (first 2–3 months) without complaints or prolonged inactivity, their likelihood of churning drops substantially.
    * **3. Recommendations:** Deploy automated early-warning triggers when any customer crosses 7 days without an order or logs a complaint, and allocate retention resources heavily toward Month 0–2 cohorts.
    """)

# PAGE 4: CASHBACK & PROMOTIONS 
elif page == pages[4]:
    st.write("### 4th Result: Cashback & Promotion Effectiveness")

   
    col_l, col_c, col_r = st.columns([1, 2, 1])
    with col_c:
        st.image("cashback.jpg", use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(fig8, use_container_width=True)
    with col2:
        st.plotly_chart(fig4, use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(Cashback_Box, use_container_width=True)
    with col4:
        st.plotly_chart(cashback_cat_viol, use_container_width=True)

    st.markdown("""
    * **1. Analysis:** **At-Risk** customers use nearly as many coupons (2.13) as **Good Customers** (2.34), whereas **Regular** customers use noticeably fewer (1.47). Both the Box Plot and Violin Plot show multimodal cashback distributions across segments, with **Good Customers** and **At-Risk** users clustering in higher cashback tiers than **Regular** users, while churn across cashback bins remains non-linear.
    * **2. Interpretation:** Discount coupons alone do not create true loyalty—**At-Risk** customers actively redeem coupons yet still churn. Higher cashback amounts are largely tied to higher-value order categories (like Mobile Phones and Laptops) rather than automatically preventing attrition.
    * **3. Recommendations:** Stop relying on blanket coupon distribution to retain **At-Risk** users; instead, pair targeted cashback incentives with service-quality improvements and personalized re-engagement offers for promising **Regular** customers.
    """)

# PAGE 5: HEATMAP ANALYSIS
elif page == pages[5]:
    st.write("### Heatmap Analysis: Multi-Dimensional Churn Patterns")

    col1, col2 = st.columns(2)
    with col1:
        st.write("#### Usage Level vs. Satisfaction Level")
        fig_hm1, ax1 = plt.subplots(figsize=(6, 4.5))
        sns.heatmap(
            heatmap_churn,
            annot=True,
            fmt='.2f',
            cmap='Reds',
            linewidths=1,
            linecolor='white',
            cbar_kws={'label': 'Churn Rate (%)'},
            ax=ax1
        )
        ax1.set_title('Churn Rate (%) by Usage & Satisfaction')
        st.pyplot(fig_hm1)

    with col2:
        st.write("#### Customer Segment vs. Complaint Status")
        heatmap_seg_comp = pd.crosstab(
            index=df['CustomerCategory'],
            columns=df['Complain'].map({0: 'No Complaint', 1: 'Complaint'}),
            values=df['Churn'],
            aggfunc='mean'
        ) * 100
        fig_hm2, ax2 = plt.subplots(figsize=(6, 4.5))
        sns.heatmap(
            heatmap_seg_comp.round(2),
            annot=True,
            fmt='.2f',
            cmap='Reds',
            linewidths=1,
            linecolor='white',
            cbar_kws={'label': 'Churn Rate (%)'},
            ax=ax2
        )
        ax2.set_title('Churn Rate (%) by Segment & Complaint')
        st.pyplot(fig_hm2)

    st.markdown("""
    * **1. Analysis:** The left heatmap maps churn rates across combinations of `UsageLevel` and `SatisfactionLevel`, showing that churn persists across multiple engagement tiers rather than clustering solely in low-usage groups. The right heatmap cross-examines `CustomerCategory` against `Complain`, highlighting how complaints amplify churn risk within segments.
    * **2. Interpretation:** Two-dimensional heatmaps reveal interaction effects that single-variable charts miss—specifically, high app usage does not protect a customer from churning when service friction or complaints occur.
    * **3. Recommendations:** Use multi-factor risk scoring (combining behavioral segment, complaint history, and usage shifts) rather than relying on a single metric like app hours or satisfaction score to trigger retention campaigns.
    """)

# PAGE 6: INTERACTIVE DASHBOARD 
elif page == pages[6]:
    st.write("### Dashboard")

    df_dash = df.copy()
    for c in ["CustomerCategory", "PreferedOrderCat", "Gender", "PreferredLoginDevice"]:
        df_dash[c] = df_dash[c].astype(str)

    st.sidebar.header("Select a filter")
    seg_filter = st.sidebar.multiselect(
        "CustomerCategory",
        options=df_dash["CustomerCategory"].unique(),
        default=df_dash["CustomerCategory"].unique()
    )
    cat_filter = st.sidebar.multiselect(
        "PreferedOrderCat",
        options=df_dash["PreferedOrderCat"].unique(),
        default=df_dash["PreferedOrderCat"].unique()
    )
    gen_filter = st.sidebar.multiselect(
        "Gender",
        options=df_dash["Gender"].unique(),
        default=df_dash["Gender"].unique()
    )
    dev_filter = st.sidebar.multiselect(
        "PreferredLoginDevice",
        options=df_dash["PreferredLoginDevice"].unique(),
        default=df_dash["PreferredLoginDevice"].unique()
    )

    df_filtered = df_dash[
        (df_dash["CustomerCategory"].isin(seg_filter)) &
        (df_dash["PreferedOrderCat"].isin(cat_filter)) &
        (df_dash["Gender"].isin(gen_filter)) &
        (df_dash["PreferredLoginDevice"].isin(dev_filter))
    ]

    if st.checkbox("Display filtered dataframe"):
        st.dataframe(df_filtered)

    col = st.columns((2, 3, 2), gap='medium')

    with col[0]:
        cat_counts_f = df_filtered['CustomerCategory'].value_counts()
        pie_filtered = px.pie(
            values=cat_counts_f.values,
            names=cat_counts_f.index,
            title='Segments Share',
            color=cat_counts_f.index,
            color_discrete_map={'Good Customer': 'teal', 'Regular': '#636EFA', 'At-Risk': 'salmon'},
            hole=0.4
        )
        st.plotly_chart(pie_filtered, use_container_width=True)

    with col[1]:
        violin_filtered = px.violin(
            df_filtered,
            x='CustomerCategory',
            y='CashbackAmount',
            color='CustomerCategory',
            box=True,
            points=False,
            title='Cashback Distribution by Segment',
            color_discrete_map={'Good Customer': 'teal', 'Regular': '#636EFA', 'At-Risk': 'salmon'}
        )
        st.plotly_chart(violin_filtered, use_container_width=True)

    with col[2]:
        mean_cb_f = df_filtered.groupby('CustomerCategory')['CashbackAmount'].mean().round(2)
        bar_filtered = px.bar(
            mean_cb_f,
            x=mean_cb_f.index,
            y='CashbackAmount',
            text='CashbackAmount',
            color=mean_cb_f.index,
            title='Average Cashback Amount',
            color_discrete_map={'Good Customer': 'teal', 'Regular': '#636EFA', 'At-Risk': 'salmon'}
        )
        st.plotly_chart(bar_filtered, use_container_width=True)
        












