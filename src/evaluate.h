#pragma once
#include <vector>
#include <string>
#include <map>
#include "loader.h"
using namespace std;

void ROCValues(const vector<double> &normalScores, const vector<double> &attackScores, string csvPath);
double findThreshold(vector<double> scores, double targetRate);
void splitScores(vector<double> scores, vector<double> &A, vector<double> &B);
double fractionBelow(const vector<double> &scores, double threshold);
void typewiseDetection(const vector<Trace> &attackTraces, double threshold);
string getAttackType(string folder);
map<string, vector<double>> scoresByType(const vector<Trace> &attackTraces);
void ROCValuesByType(const vector<double> &normalScores, const map<string, vector<double>> &attackByType, string csvPath);
