import pandas as pd

def load_student_data(path="school_data/students.csv"):
    df = pd.read_csv(path, encoding="utf-8")
    return df

def search_student(df, name):
    result = df[df["姓名"].str.contains(name, na=False)]
    return result