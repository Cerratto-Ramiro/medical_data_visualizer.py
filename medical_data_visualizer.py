import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

#Import the data from medical_examination.csv and assign it to the df variable.
df = pd.read_csv("Medical_examination.csv")

#Add an overweight column to the data. To determine if a person is overweight, first calculate their BMI by dividing their weight in kilograms by the square of their height in meters. If that value is > 25 then the person is overweight. Use the value 0 for NOT overweight and the value 1 for overweight.
df["overweight"] = (df["weight"] / (df["height"] / 100) ** 2 > 25).astype(int)

#Normalize data by making 0 always good and 1 always bad. If the value of cholesterol or gluc is 1, set the value to 0. If the value is more than 1, set the value to 1.
df["cholesterol"] = (df['cholesterol'] > 1).astype(int)
df["gluc"] = (df['gluc'] > 1).astype(int)

#Draw the Categorical Plot in the draw_cat_plot function.
def draw_cat_plot():
    #Create a DataFrame for the cat plot using pd.melt with values from cholesterol, gluc, smoke, alco, active, and overweight in the df_cat variable.
    df_cat = pd.melt(df,
                 id_vars=["id", "cardio"],
                 value_vars=["cholesterol", "gluc", "smoke", "alco", "active", "overweight"]
)
#Group and reformat the data in df_cat to split it by cardio. Show the counts of each feature. You will have to rename one of the columns for the catplot to work correctly.
    df_cat = df_cat.groupby(["cardio", "variable", "value"]).size().reset_index(name="total")
#Convert the data into long format and create a chart that shows the value counts of the categorical features using the following method provided by the seaborn library import: sns.catplot().
#Get the figure for the output and store it in the fig variable.   
    fig = sns.catplot(
        data=df_cat,
        kind="bar",
        x="variable",
        y="total",
        hue="value"
    )
    return fig

#Do not modify the next two lines.
fig = draw_cat_plot()
fig.savefig('catplot.png')

#Draw the Heat Map in the draw_heat_map function.
#11
def draw_heat_map():

    df_heat = df[
        (df["ap_lo"] <= df["ap_hi"]) &
        (df["height"] >= df["height"].quantile(0.025)) &
        (df["height"] <= df["height"].quantile(0.975)) &
        (df["weight"] >= df["weight"].quantile(0.025)) &
        (df["weight"] <= df["weight"].quantile(0.975))
    ]

    corr = df_heat.corr(numeric_only = True)

    mask = np.triu(np.ones_like(corr, dtype=bool))

    fig, ax = plt.subplots(figsize=(12, 10))

    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".1f",
        center=0,
        square=True,
        linewidths=0.5,
        ax=ax
    )

    return fig
