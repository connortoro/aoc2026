with open('day_one_input.txt') as file:
  numbers = [int(line.strip()) for line in file if line.strip()]


# Part 1
freq = [0] * (max(numbers) + 1)
for num in numbers:
  freq[num] += 1

result = []
for i in range(3):
  max_tally = 0
  candidate = -1
  for num, tally in enumerate(freq):
    if tally > max_tally:
      candidate = num
      max_tally = tally
  result.append(candidate)
  freq[candidate] = 0


#print(result[0] * result[1] * result[2])


# Part 2
freq = [0] * (max(numbers) + 1)
for num in numbers:
  freq[num] += 1

result = []
for i in range(3):
  min_tally = len(numbers)
  candidate = -1
  for num, tally in enumerate(freq):
    if tally == 0:
      continue
    if tally < min_tally:
      candidate = num
      min_tally = tally
  result.append(candidate)
  freq[candidate] = len(numbers)

print(result)
print(result[0] * result[1] * result[2])
