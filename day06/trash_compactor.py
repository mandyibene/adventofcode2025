def parseWorksheet(file) :
        with open(file, 'r') as f:
            lines = f.read().split('\n')
        return lines

def resolveMathProblems(lines):
        operatorsArr = lines[-1].split()
        resultsArr = [int(num) for num in lines[0].split()] # initialize with first line

        for line in lines[1:len(lines)-1] :
              lineArr = line.split()
              for i in range(0, len(lineArr)) :
                    if operatorsArr[i] == "+" :
                          resultsArr[i] += int(lineArr[i])
                    else :
                          resultsArr[i] *= int(lineArr[i])

        return resultsArr

def resolveMathProblemsCephalopodWay(lines):
        operatorsArr = lines[-1].split()
        problemsResults = [0 if operator == "+" else 1 for operator in operatorsArr]

        k = len(operatorsArr)-1

        for i in range(len(lines[0])-1, -1, -1) :    
              num = ""
              for j in range(0, len(lines)-1) :
                    if lines[j][i].isdigit() :
                          num += lines[j][i] # reconstruct number horizontally
              if num.isdigit() :
                    if operatorsArr[k] == "+" :
                          problemsResults[k] += int(num)
                    else :
                          problemsResults[k] *= int(num)
              else : # space between two problems
                    k -= 1
        
        return problemsResults

##################################################  

sheetLines = parseWorksheet("trash_compactor.txt")

results = resolveMathProblems(sheetLines)
resultsSum = sum(results)
print(resultsSum) # 5322004718681

cephalopodWayResults = resolveMathProblemsCephalopodWay(sheetLines)
cephalopodWayResultsSum = sum(cephalopodWayResults)
print(cephalopodWayResultsSum) # 9876636978528