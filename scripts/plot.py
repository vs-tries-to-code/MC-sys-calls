import matplotlib.pyplot as plt
import pandas as pd
import os 

def getRoot():
    scriptPath = os.path.abspath(__file__)

    scriptDir = os.path.dirname(scriptPath)

    return os.path.dirname(scriptDir)

def plotROC(csvPath, imagePath):
   data = pd.read_csv(csvPath)

   for column in data.columns[2:]:
       plt.plot(data["false_alarm_rate"], data[column], label=column)
   plt.plot([0, 1], [0, 1], linestyle="--", color="gray", label="random guessing")

   plt.xlabel("False alarm rate")
   plt.ylabel("Detection rate")
   plt.legend()
   plt.savefig(imagePath)

root = getRoot()
csvPath = os.path.join(root, "results", "roc_order1.csv" )
imgPath = os.path.join(root, "results", "roc_order1.png" )
plotROC(csvPath, imgPath)
   