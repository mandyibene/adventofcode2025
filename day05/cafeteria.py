class Inventory:  
    def __init__(self, database):
        self.freshRanges, self.availableIngredients = self.parseDatabase(database)
        self.joinedRanges = self.joinOverlappingRanges()

    def countAvailableFreshIngredients(self) :
        counter = 0
        for id in self.availableIngredients :
            fresh = False
            for freshRange in self.freshRanges :
                # if id of ingredient in fresh range
                if id >= freshRange[0] and id <= freshRange[1] :
                    fresh = True
                if fresh :
                  break
            if fresh :
                counter += 1
        
        return counter
    
    def countFreshIngredients(self) :
        counter = 0
        for freshRange in self.joinedRanges :
            counter += freshRange[1] - freshRange[0] + 1
        return counter
    
    def joinOverlappingRanges(self) :
        # orders ranges by ascending order of their infimum 
        sortedRanges = sorted(self.freshRanges, key=lambda x: x[0])
        newRanges = []
        previousRange = sortedRanges[0]
        for i in range(1, len(sortedRanges)) :
            # if current range overlap with previous range, merge them
            if sortedRanges[i][0] <= previousRange[1] :
                supremum = sortedRanges[i][1] if sortedRanges[i-1][1] < sortedRanges[i][1] else sortedRanges[i-1][1]
                previousRange[1] = supremum
            # else, add the previous range built so far to the new list of range
            else :
                newRanges.append(previousRange)
                previousRange = sortedRanges[i]
        newRanges.append(previousRange) # don't forget to add the last range
        return newRanges

    
    def parseDatabase(self, file):
        with open(file, 'r') as f:
            inputArr = f.read().split('\n')
        
        blankLineIndex = inputArr.index("")
        
        rawRanges = [rawRange.split("-") for rawRange in inputArr[:blankLineIndex]]
        ranges = [[int(x) for x in freshRange] for freshRange in rawRanges]
        
        availableIngredients = [int(id) for id in inputArr[blankLineIndex+1:]]

        return ranges, availableIngredients
        

inventory = Inventory("cafeteria_input.txt")
# print(inventory.freshRanges)
# print(inventory.joinedRanges)
print(inventory.countAvailableFreshIngredients()) # 623
print(inventory.countFreshIngredients()) # 353507173555373