def bank_joltage(bank, num_batteries) :
  """
  Find the largest possible joltage based on the number of batteries to turn on.
  
  The joltage that the bank produces is equal to the number formed by the digits on the batteries that are turned on. Batteries are not rearranged.

  Parameters
  ----------
  bank : string
    the bank of batteries, each digit is the joltage of the battery
  num_batteries : int
    number of batteries to turn on
  """
  global verbose
  global verboseOutput
  
  joltage = ""
  last_battery_index = 0
  
  # For each battery to turn on, we make sure that there is enough batteries after
  # e.g. If we need 12 batteries and we already turned on 2 batteries, when choosing the 3rd battery we do so that next loop there will be at least 9 batteries.
  for i in range(num_batteries, 0, -1) :
     sequence = [int(j) for j in list(bank[last_battery_index:len(bank)-i+1])]
     joltage += str(max(sequence))
     last_battery_index += sequence.index(max(sequence)) +1
     
     if verbose :
      verboseOutput += f"{sequence}\t{max(sequence)}\t{sequence.index(max(sequence))}\n\n"
  
  return int(joltage)

def total_output_joltage(banks, num_batteries=12) :
  global verbose
  global verboseOutput
  if verbose :
    verboseOutput += f"{'#'*30}\nNUMBER OF BATTERIES = {num_batteries}\n\n"
  
  sum = 0
  for bank in banks :
    joltage = bank_joltage(bank, num_batteries)
    sum += joltage
  
  if verbose :
    verboseOutput += "\n\n"

  return sum

def parseInput(file):
  with open(file, 'r') as f:
    inputArr = f.read().split('\n')
  return inputArr

##################################################

verbose = True
verboseOutput = ""

banks = parseInput("lobby_input.txt")

total_joltage_2 = total_output_joltage(banks, 2)
total_joltage_12 = total_output_joltage(banks, 12)

if verbose :
  verboseOutput = verboseOutput.strip("\n")
  with open('lobby_verbose.txt', 'w') as f:
        f.write(f"{verboseOutput}")

print(f"Total ouput joltage 2 batteries = {total_joltage_2}") # 17427
print(f"Total ouput joltage 12 batteries = {total_joltage_12}") # 173161749617495