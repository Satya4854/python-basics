print("===== Personal Diary =====")

note = input("Write your daily note: ")

with open("diary.txt", "a") as file:
    file.write(note + "\n")

print("Your note saved successfully!")

with open("diary.txt", "r") as file:
    data = file.read()

print("\nYour Diary:")
print(data)
