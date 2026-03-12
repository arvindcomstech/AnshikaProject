import pandas as pd
import os

FILE_NAME = "data.xlsx"

# Create file if not exists
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=["ID","Name","Age","Department","Salary"])
    df.to_excel(FILE_NAME,index=False)

def load_data():
    return pd.read_excel(FILE_NAME)

def save_data(df):
    df.to_excel(FILE_NAME,index=False)

# CREATE
def add_record():
    df = load_data()
    
    id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    dept = input("Enter Department: ")
    salary = int(input("Enter Salary: "))
    
    new_data = {
        "ID":id,
        "Name":name,
        "Age":age,
        "Department":dept,
        "Salary":salary
    }
    
    df = pd.concat([df,pd.DataFrame([new_data])],ignore_index=True)
    save_data(df)
    
    print("Record Added Successfully")

# READ
def view_records():
    df = load_data()
    print(df)

# UPDATE
def update_record():
    df = load_data()
    
    id = int(input("Enter ID to update: "))
    
    if id in df["ID"].values:
        name = input("New Name: ")
        age = int(input("New Age: "))
        dept = input("New Department: ")
        salary = int(input("New Salary: "))
        
        df.loc[df["ID"]==id,["Name","Age","Department","Salary"]] = [name,age,dept,salary]
        
        save_data(df)
        
        print("Record Updated")
        
    else:
        print("Record not found")

# DELETE
def delete_record():
    df = load_data()
    
    id = int(input("Enter ID to delete: "))
    
    df = df[df["ID"]!=id]
    
    save_data(df)
    
    print("Record Deleted")

# DATA ANALYSIS
def data_analysis():
    df = load_data()
    
    print("\nTotal Employees:",len(df))
    
    print("\nAverage Salary:")
    print(df["Salary"].mean())
    
    print("\nDepartment Wise Salary:")
    print(df.groupby("Department")["Salary"].mean())

# MENU
while True:
    
    print("\n----- DATA MANAGEMENT SYSTEM -----")
    print("1 Add Record")
    print("2 View Records")
    print("3 Update Record")
    print("4 Delete Record")
    print("5 Data Analysis")
    print("6 Exit")
    
    choice = input("Enter choice: ")
    
    if choice=="1":
        add_record()
        
    elif choice=="2":
        view_records()
        
    elif choice=="3":
        update_record()
        
    elif choice=="4":
        delete_record()
        
    elif choice=="5":
        data_analysis()
        
    elif choice=="6":
        break
        
    else:
        print("Invalid Choice")
