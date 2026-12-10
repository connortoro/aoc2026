with open('day_four_input.txt') as file:
  barcodes = [(line.strip()) for line in file if line.strip()]


def min_intructions(barcode):
  for instruction_size in range(1, len(barcode)+1):
    instruction = ['?'] * instruction_size
    for i in range(len(barcode)):
      if barcode[i] == '?':
        if i == len(barcode) - 1:
          return instruction_size
        continue
      elif instruction[i % instruction_size] != '?' and instruction[i % instruction_size] != barcode[i]:
        break
      else:
        if i == len(barcode) - 1:
          return instruction_size
        instruction[i % instruction_size] = barcode[i]

total = 0
for barcode in barcodes:
  total += min_intructions(barcode)
print(total)

mega_barcode = ''
for barcode in barcodes:
  mega_barcode += barcode
print(min_intructions(mega_barcode))
