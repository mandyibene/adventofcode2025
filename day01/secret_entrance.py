class Dial:  
    def __init__(self, dialRange, start):
        self.dialRange = dialRange
        self.position = start
        self.endZero = 0
        self.throughZero = 0

    def rotate(self, input):
        """
        Rotate the dial

        Parameters
        ----------
        input : string
            rotation input
        """
        global verboseOutput
        global verbose

        direction = input[:1]

        # number of times the dial makes a full rotation
        self.throughZero += int(input[1:]) // self.dialRange
        
        # remaining ticks to be done
        rotation = int(input[1:]) % self.dialRange
        if direction == "L":
            rotation *= -1

        if verbose :
            verboseOutput += '{: <6}\t{: >4}\t'.format(input, rotation)
            verboseOutput += '{: >2}\t'.format(int(input[1:]) // self.dialRange)


        if self.position + rotation > self.dialRange - 1:
            self.position += rotation - self.dialRange
            # if final position is not 0, it went through :
            if self.position != 0 :
                self.throughZero += 1
        elif self.position + rotation < 0 :
            # if position was not 0 it will go through :
            if self.position != 0 :
                self.throughZero += 1
            self.position += rotation + self.dialRange
        else : # dial won't get through zero
            self.position += rotation
        
        # if final position is 0
        if self.position == 0:
            self.endZero += 1

        if verbose :
            verboseOutput += '{: >3}\t'.format(self.position)
            verboseOutput += '{: >7}\t{: >7}\n'.format(self.throughZero, self.endZero)

    def parseInput(file):
        with open(file, 'r') as f:
            inputArr = f.read().split('\n')
        return inputArr

##################################################

# Debug
verbose = True
verboseOutput = ""

# Create dial and rotate 
dial = Dial(100, 50)
inputArr = Dial.parseInput("secret_entrance_input.txt")

if verbose :
    verboseOutput += "{: <6}\t{: >4}\t{: >2}\t{: >3}\t{: >7}\t{: >7}\n".format("INP", "ROT%", "//", "POS", "THROUGH", "END")

for input in inputArr:
    dial.rotate(input)

if verbose :
    with open('secret_entrance_verbose.txt', 'w') as f:
        f.write(f"{verboseOutput}\n")

# Results
print(f"Final position: {dial.position}")
print(f"Rotations that end by pointing at zero: {dial.endZero}")
print(f"Ticks that pass through zero (not end at): {dial.throughZero}")
print(f"Ticks that points at zero: {dial.throughZero + dial.endZero}")