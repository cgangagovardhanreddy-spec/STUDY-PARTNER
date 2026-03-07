import pandas as pd
def make_plan(subject, hours):
    days = hours // 2
    schedule = pd.DataFrame({
        'Day': range(1,days+1),
        'Topic': [f'{subject} basics', f'{subject} advanced'],
        'Hours': 2
    })
    schedule.to_csv(f'{subject}_plan.csv', index=False)
    print("Download: *_plan.csv")
    return schedule  # Resources: hardcode links
print(make_plan('math', 10))