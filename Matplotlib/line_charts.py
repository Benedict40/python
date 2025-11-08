import matplotlib.pyplot as plt

days = ["Mon","tue","wed","thu","fri","sat","sun"]
visits = [250,270,300,350,400,420]

plt.plot(days,visits)
plt.title("Website traffic over a week")
plt.xlabel("days of the week")
plt.ylabel("number of visitors")
plt.show()
plt.plot(days,visits,color = "green", linestyle ="--", linewidth =2)
plt.title("websites traffic over a week")
plt.xlabel("days of the week")
plt.ylabel("number of visitors")

plt.plot(days,visits,color = "blue",linestyle="-",marker="o")
plt.title("websites traffice over a week")
plt.xlabel("days of the week"
plt.ylabel("number of visitors")

visits_b = [200,230,250,300,320,350]
plt.plot(days,visits,label = "website A", color ="")