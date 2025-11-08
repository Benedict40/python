import matplotlib.pyplot as plt

departments = ["IT","finance","HR"]
salaries = [60000,70000,50000]

plt.bar(departments,salaries,color = ["blue","green","orange"],width = 0.5)
plt.title("Average salaries by Department")
plt.xlabel("department")
plt.ylabel("average salary")


plt.bar(departments,salaries,color = "purple")
plt.title("Average salaries by Department")
plt.xlabel("Department")
plt.ylabel("Averge salary")

plt.show()
