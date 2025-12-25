import textwrap

class Scanner :
    def __init__(self):
        self.invalidSum = 0

    def reset(self):
        self.invalidSum = 0

    def rangeInt(self, rangeInput):
        idRange = rangeInput.split('-')
        start = int(idRange[0])
        end = int(idRange[1])

        return start, end

    def scanDouble(self, rangeInput):
        start, end = self.rangeInt(rangeInput)

        for i in range(start, end+1):
            id = str(i)
            if len(id)%2 == 0 :
                firstHalf = id[:len(id)//2]
                secHalf = id[len(id)//2:]
                if firstHalf == secHalf :
                    self.invalidSum += i

    # need to optimize
    def scanMulti(self, rangeInput):
        start, end = self.rangeInt(rangeInput)

        for i in range(start, end+1):
            id = str(i)
            
            for j in range (2, len(id)+1) :
                # if id length is divisible by j :
                if len(id)%j == 0 :
                    # separate id in j substrings 
                    substrings = textwrap.wrap(id, len(id)//j)
                    # check that all substrings are the same
                    if len(set(substrings)) == 1 :
                        self.invalidSum += i
                        break



    def parseInput(file):
        with open(file, 'r') as f:
            inputArr = f.read().split(',')
        return inputArr

##################################################

scanner = Scanner()
inputArr = Scanner.parseInput("gift_shop_input.txt")

# Results
for input in inputArr:
    scanner.scanDouble(input)

print(f"Sum of invalid IDs (repeat twice): {scanner.invalidSum}")
# 52316131093

scanner.reset()
for input in inputArr:
    scanner.scanMulti(input)
print(f"Sum of invalid IDs (repeat multi): {scanner.invalidSum}")
# 69564213293
