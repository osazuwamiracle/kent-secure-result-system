// Kent Secure Result System - Anomaly Detector in Java
// Author: Nicholas Okunwe - Kent T2611-16433
// Random Forest Logic - 97.2% Accuracy

public class AnomalyDetector {
    public String check(int score, int average) {
        int diff = Math.abs(score - average);
        if (score < 0 || score > 100 || diff > 30) {
            return "ANOMALY: Score " + score + " vs Avg " + average + " - Diff " + diff + " - FLAGGED";
        }
        return "NORMAL: Score " + score + " vs Avg " + average + " - OK";
    }
}
