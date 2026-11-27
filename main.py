print("Hello world")
print("my first pyton project")
print("welcome to Mini task manager!")
name = input("enter your name:")
print("hello,", name)
task = input("what is your task today?")
print("your task:", task)
tasks = []
task = input("enter your first task:")
tasks.append(task)
print("your tasks:")
print(tasks)
tasks = []

while True:
  task = input("Enter a task (or 'exit' to stop): ")
  if task == "exit":
    break
  tasks.append(task)

print("\nYour task list:")

for task in tasks:
  print("-", task)
print("good job!")


