

import pandas as pd
import numpy as np
from scipy import stats


aqi = pd.read_csv('c4_epa_air_quality.csv')


# ## Step 2: Data Exploration

print("Use head() to show a sample of data")
print(aqi.head())

print("Use describe() to summarize AQI")
print(aqi.describe(include='all'))

print("For a more thorough examination of observations by state use values_counts()")
print(aqi['state_name'].value_counts())

print(aqi['county_name'].value_counts())


# ## Step 3. Statistical Tests
# 
# Before you proceed, recall the following steps for conducting hypothesis testing:
# 
# 1. Formulate the null hypothesis and the alternative hypothesis.<br>
# 2. Set the significance level.<br>
# 3. Determine the appropriate test procedure.<br>
# 4. Compute the p-value.<br>
# 5. Draw your conclusion.

# ### Hypothesis 1: ROA is considering a metropolitan-focused approach. Within California, they want to know if the mean AQI in Los Angeles County is statistically different from the rest of California.
# 

ca_la = aqi[aqi['county_name']=='Los Angeles']
ca_other = aqi[(aqi['state_name']=='California') & (aqi['county_name']!='Los Angeles')]

# **Formulate  null and alternative hypotheses:**
# 
# *   $H_0$: There is no difference in the mean AQI between Los Angeles County and the rest of California.
# *   $H_A$: There is a difference in the mean AQI between Los Angeles County and the rest of California.
# 

# #### Set the significance level:

# For this analysis, the significance level is 5%
significance_level = 0.05
significance_level


# #### Determine the appropriate test procedure:

# #### Compute the P-value

# p-value 
stats.ttest_ind(a=ca_la['aqi'], b=ca_other['aqi'], equal_var=False)


# #### **Question 2. What is your P-value for hypothesis 1, and what does this indicate for your null hypothesis?**

# with a pvalue of .049% of seeing at least an aqi difference of 2.11 or greater between LA County and the rest of California in the event that there is no statistical difference, being far below the threshold of 5% we can confidently reject the null hypothesis and offer that there is a statistically relevant difference between LA County's air quality and the rest of California. 

# ### Hypothesis 2: With limited resources, ROA has to choose between New York and Ohio for their next regional office. Does New York have a lower AQI than Ohio?
# 

# In[99]:

ny = aqi[aqi['state_name']=='New York']
ohio = aqi[aqi['state_name']=='Ohio']


# ####hypothesis:

# **Formulate your null and alternative hypotheses:**
# 
# *   $H_0$: The mean AQI of New York is greater than or equal to that of Ohio.
# *   $H_A$: The mean AQI of New York is **below** that of Ohio.
# 

# #### Significance Level (remains at 5%)

# #### Determine the appropriate test procedure:

# 

# #### Compute the P-value

# In[100]:


# Compute  p-value 
tstat,pvalue = stats.ttest_ind(a=ny['aqi'], b=ohio['aqi'], alternative='less', equal_var=False)
tstat, pvalue


# #### **Question 3. What is your P-value for hypothesis 2, and what does this indicate for your null hypothesis?**

#  While the pvalue is below 5%, the tstat is below 0 meaning we reject the null hypothesis in favor of the alternative hypothesis. 

# ###  Hypothesis 3: A new policy will affect those states with a mean AQI of 10 or greater. Will Michigan be affected by this new policy?
#

# In[101]:

michigan = aqi[aqi['state_name']=='Michigan']


# #### hypothesis:


# 
# *   $H_0$: The mean AQI of Michigan is less than or equal to 10.
# *   $H_A$: The mean AQI of Michigan is greater than 10.
# 

# #### Significance Level (remains at 5%)

# #### Determine the appropriate test procedure:

# Here, you are comparing one sample mean relative to a particular value in one direction. Therefore, you will utilize a **one-sample  𝑡-test**. 

# #### Compute the P-value

# In[102]:


#  p-value 

tstat, pvalue = stats.ttest_1samp(michigan['aqi'], 10, alternative='greater')
print(tstat)
print(pvalue)


