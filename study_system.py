import pandas as pd
import random
df=pd.read_csv("data.csv")
df["Subject"]=df["Subject"].astype(str).str.strip()
df["Class"]=df["Class"].astype(str).str.strip()
def get_subjects():
    return df["Subject"].unique()
def get_classes():
    return df["Class"].unique()
def generate_schedule(subject,class_level,total_hours,days):
    subject=str(subject).strip()
    class_level=str(class_level).strip()
    filtered=df[(df["Subject"]==subject)&(df["Class"]==class_level)]
    if filtered.empty:
        return None
    chapters=list(filtered["Chapter"].unique())
    daily_hours=total_hours/days
    chapter_hours=total_hours/len(chapters)
    remaining=[chapter_hours]*len(chapters)
    index=0
    schedule=[]
    for day in range(days):
        day_plan=[]
        hours_left=daily_hours
        while hours_left>0 and index<len(chapters):
            if remaining[index]<=hours_left:
                day_plan.append((chapters[index],remaining[index]))
                hours_left-=remaining[index]
                remaining[index]=0
                index+=1
            else:
                day_plan.append((chapters[index],hours_left))
                remaining[index]-=hours_left
                hours_left=0
        schedule.append(day_plan)
    return schedule
def generate_fill_blank(subject,class_level):
    subject=str(subject).strip()
    class_level=str(class_level).strip()
    filtered=df[(df["Subject"]==subject)&(df["Class"]==class_level)]
    if filtered.empty:
        return None
    row=filtered.sample(1).iloc[0]
    keywords=[k.strip() for k in row["Keywords"].split(",")]
    valid=[k for k in keywords if k.lower() in row["Summary"].lower()]
    if not valid:
        return None
    keyword=random.choice(valid)
    question=row["Summary"].replace(keyword,"______")
    return question,keyword