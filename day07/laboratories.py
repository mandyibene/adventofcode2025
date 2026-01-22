from collections import defaultdict

class TachyonManifold :
  def __init__(self, diagramFile):
    self.diagram = self._parseDiagramFile(diagramFile)
    self.numSplits = 0
    self.numTimelines = 0

  def _parseDiagramFile(self, file) :
    with open(file, 'r') as f:
        diagram = f.read().split('\n')
    return diagram
  
  def _getBeamStartIndex(self) :
     return self.diagram[0].index("S")
  
  def shootTachyonBeam(self):
        splitCounter = 0
        beams = {self._getBeamStartIndex(): 1}

        for i in range(1, len(self.diagram)):
            line = self.diagram[i]
            newBeams = defaultdict(int)
            for k, v in beams.items():
                if line[k] == '.':
                    newBeams[k] += v
                else:
                    splitCounter += 1
                    newBeams[k - 1] += v
                    newBeams[k + 1] += v
            beams = newBeams
        
        self.numSplits = splitCounter
        self.numTimelines = sum(beams.values())
  
##################################################

tachyonManifold = TachyonManifold("laboratories.txt")
splitCounter = tachyonManifold.shootTachyonBeam()
print(tachyonManifold.numSplits) # 1649
print(tachyonManifold.numTimelines) # 16937871060075