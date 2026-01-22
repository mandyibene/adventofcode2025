import math
import numpy as np
import copy
from collections import Counter

class ChristmasDecoration :
    
    def __init__(self, file):
      self.boxesCoordinates = self._parseFile(file)
      self.numBoxes = len(self.boxesCoordinates)
      self.boxesDistances = np.full((self.numBoxes, self.numBoxes), np.nan)
      self.circuits = {}
      self.numBoxesPerCircuits = []
      self.last2Boxes = []

    def _parseFile(self, file) :
      with open(file, 'r') as f:
        lines = f.read().split('\n')
      
      boxCoordinates = [list(map(int, line.split(","))) for line in lines]

      return boxCoordinates
    
    def calculateBoxesDistances(self) :
      for i in range(0, self.numBoxes) :
        for j in range(i+1, self.numBoxes) :
            self.boxesDistances[i][j] =  self.calculateDistanceBetweenTwoPoints3D(self.boxesCoordinates[i], self.boxesCoordinates[j])
    
    def connectJunctionBoxes(self, numConnections=-1) :
      boxesDistances = copy.deepcopy(self.boxesDistances)
      multiBoxesCircuitNum = 1
      numCables = numConnections

      if numConnections == -1 :
        numCables = int((self.numBoxes**2 - self.numBoxes)/2)

      for cable in range(numCables) :
        try :
          minDistFlatIndex = np.nanargmin(boxesDistances) # index of the 2 boxes with min distance
          box1 = minDistFlatIndex // self.numBoxes
          box2 = minDistFlatIndex % self.numBoxes
          self.last2Boxes = [box1, box2] # store index of last 2 boxes to be connected
          if box1 not in self.circuits and box2 not in self.circuits : # add both boxes to the same circuit
            self.circuits[box1] = multiBoxesCircuitNum
            self.circuits[box2] = multiBoxesCircuitNum
            multiBoxesCircuitNum += 1
          elif box1 in self.circuits and box2 in self.circuits : # merge the circuits of the 2 boxes
            circuit1Num = self.circuits[box1]
            circuit2Boxes = [k for k, v in self.circuits.items() if v == self.circuits[box2]]
            for box in circuit2Boxes :
              self.circuits[box] = circuit1Num
          elif box1 not in self.circuits : # add box1 to box2's circuit
            self.circuits[box1] = self.circuits[box2]
          elif box2 not in self.circuits : # add box2 to box1's circuit
            self.circuits[box2] = self.circuits[box1]
          boxesDistances[box1][box2] = np.nan # remove the distance from matrix to search for next min distance
          
          # if all boxes are in the same circuit, no need to continue
          if len(self.circuits) == self.numBoxes and len(list(set(self.circuits.values()))) == 1 :
            break

        except ValueError : # All NaN matrix, all boxes are in a circuit with at least one other box 
          break
      
      numBoxesInConnections = len(self.circuits) # number of boxes that are connected with at least one other box
      numSingleBoxes = self.numBoxes - numBoxesInConnections # number of circuits with only one box
      self.numBoxesPerCircuits = list(Counter(self.circuits.values()).values()) # list number of boxes for each circuit with multiple boxes
      self.numBoxesPerCircuits += numSingleBoxes * [1] # add for all circuits with single boxes 
      self.numBoxesPerCircuits.sort(reverse = True) # descending order

    def energyProduced(self) :
      return math.prod(self.numBoxesPerCircuits[:3])

    def countBoxesPerCircuits(self) :
      return
    
    def calculateDistanceBetweenTwoPoints3D(self, p1, p2) :
      distance = math.sqrt((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2 + (p2[2]-p1[2])**2)
      return distance
      
             
    
##################################################

christmasDecoration = ChristmasDecoration("playground.txt")
christmasDecoration.calculateBoxesDistances()

christmasDecoration.connectJunctionBoxes(1000)
print(christmasDecoration.energyProduced()) # part 1 : 102816

christmasDecoration.connectJunctionBoxes()
lastBox1XYZ = christmasDecoration.boxesCoordinates[christmasDecoration.last2Boxes[0]]
lastBox2XYZ = christmasDecoration.boxesCoordinates[christmasDecoration.last2Boxes[1]]
# print(lastBox1XYZ)
# print(lastBox2XYZ)
print(lastBox1XYZ[0]*lastBox2XYZ[0]) # part 2 : 100011612