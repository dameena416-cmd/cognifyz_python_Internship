import matplotlib.pyplot as plt
subjects = ["python" ,"java","c++","javascript","sql"]
students = ["9","1","2","5","7"]
plt.bar(subjects, students)

plt.title("students Interested in programming languages")
plt.xlabel("programming Languages")
plt.ylabel("Number of students")

plt.show()
