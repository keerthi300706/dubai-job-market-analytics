import pandas as pd
import random
from faker import Faker

fake = Faker()

sectors = {
    "Tech":["Python","SQL","Power BI","AI","Excel"],
    "Finance":["Excel","SAP","Accounting","Finance"],
    "Healthcare":["Medical Data","Excel","Analytics"],
    "Real Estate":["CRM","Sales","Excel"],
    "Hospitality":["Management","Customer Service"]
}

jobs = [
    "Data Analyst",
    "Software Engineer",
    "Accountant",
    "HR Analyst",
    "Business Analyst"
]

data=[]

for i in range(500):

    sector=random.choice(list(sectors.keys()))

    row={
        "Job_Title":random.choice(jobs),
        "Sector":sector,
        "Skills":",".join(random.sample(sectors[sector], min(3,len(sectors[sector])))),
        "Experience_Required":random.randint(0,8),
        "Salary_AED":random.randint(3000,15000),
        "Post_Date":fake.date_between(
            start_date="-90d",
            end_date="today"
        )
    }

    data.append(row)


df=pd.DataFrame(data)

df.to_csv("dubai_jobs.csv",index=False)

print("Dataset Created")