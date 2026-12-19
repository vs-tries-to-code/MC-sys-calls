#include "loader.h"
#include "model.h"
#include "scoring.h"
#include "evaluate.h"
#include <vector>
#include <iostream>

int main(){
    vector<Trace> training   = loadDirRecursive("data/ADFA-LD/Training_Data_Master");
    vector<Trace> validation = loadDirRecursive("data/ADFA-LD/Validation_Data_Master");
    vector<Trace> attack     = loadDirRecursive("data/ADFA-LD/Attack_Data_Master");
    
    printSummary("training", training);
    printSummary("validation", validation);
    printSummary("attack", attack);

    countTransitions(training);
    calcProbability();
    
    printScoreStats("training", training);
    printScoreStats("validation", validation);
    printScoreStats("attack", attack);

    vector<double> validationScores = scoreAll(validation);

    map<string, vector<double>> attackByType = scoresByType(attack);

    ROCValuesByType(validationScores, attackByType, "results/roc_order1.csv");
    
    return 0;
}