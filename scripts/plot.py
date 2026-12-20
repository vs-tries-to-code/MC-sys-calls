import matplotlib.pyplot as plt
import pandas as pd
import os 

def AUC(falseRate, detectRate):
    area = 0.0
    for i in range(len(falseRate) - 1):
        width = falseRate[i+1] - falseRate[i]

        height = (detectRate[i+1] + detectRate[i])/2

        area += width*height

    return area
    
def getRoot():
    scriptPath = os.path.abspath(__file__)

    scriptDir = os.path.dirname(scriptPath)

    return os.path.dirname(scriptDir)

def plotROC(csvPath, imagePath):
   data = pd.read_csv(csvPath)

   for column in data.columns[2:]:
       auc = AUC(data["false_alarm_rate"], data[column])
       print(column, "AUC =", round(auc, 3))
       label = column + " (AUC = " + format(auc, ".3f") + ")"
       plt.plot(data["false_alarm_rate"], data[column], label=label)
   plt.plot([0, 1], [0, 1], linestyle="--", color="gray", label="random guessing (AUC = 0.5)")

   plt.xlabel("False alarm rate")
   plt.ylabel("Detection rate")
   plt.legend()
   plt.savefig(imagePath)

root = getRoot()
csvPath = os.path.join(root, "results", "roc_order1.csv" )
imgPath = os.path.join(root, "results", "roc_order1.png" )
plotROC(csvPath, imgPath)



   