import pandas as pd
#Create DataFrame
data = pd.DataFrame({
"Department":["IT","Finance","IT","HR","Finance","hr"],"Employee":["Alice","Bob","Charlie","Devid","Eva","Frank"]
})
print(data)
# Sort by salary ascending
sorted_salary = data.sort_values(by="Salary")
print(sorted_salary)
# Sort by salary descending
sorted_salary_desc = data.sort_values(by ="Salary",ascending=False)
print(sorted_salary_desc)
# Sort by Multiple Columns: Department then Salary
sorted_dept_salary = data.sort_values(by = ["department","Salary"])
print(sorted_dept_salary)