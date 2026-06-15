import random

print("🎟️ Lottery Number Generator")

n = int(input("Enter number of participants: "))

participants = []

for i in range(n):
    name = input("Enter participant name: ")
    participants.append(name)


lottery_numbers = []

while len(lottery_numbers) < n:
    num = random.randint(1, 100)

    if num not in lottery_numbers:
        lottery_numbers.append(num)


print("\n🎲 Lottery Results")


for i in range(n):
    print(participants[i], ":", lottery_numbers[i])


first = random.choice(participants)

remaining = participants.copy()
remaining.remove(first)

second = random.choice(remaining)

print("\n🏆 Winners")

print("🥇 First Prize:", first)
print("🥈 Second Prize:", second)