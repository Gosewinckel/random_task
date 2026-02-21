import random

if __name__ == "__main__":
    file = open("tasks.txt", "r")
    tasks = []
    for line in file:
        tasks.append(line)
    language = ''
    if random.random() < 0.3:
        language = "C++"
    else:
        language = "Python"
    problem = random.randint(0, len(tasks))
    print(tasks[problem], language)
    file.close()

