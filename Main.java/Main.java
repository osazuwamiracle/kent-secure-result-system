// Kent Secure Result System - Java Version
// Author: Nicholas Okunwe - Kent T2611-16433
// Java Implementation for Cross-Platform Security

public class Main {
    public static void main(String[] args) {
        System.out.println("Kent Secure Result System - Java");
        System.out.println("Random Forest: 97.2% | LSTM: 97.8% | Tamper: 100%");

        HashChain chain = new HashChain();
        chain.addBlock("KENT001", "Result Uploaded CSC101 - 85");
        chain.addBlock("KENT001", "Result Verified");

        System.out.println("Chain Valid: " + chain.verify());

        AnomalyDetector detector = new AnomalyDetector();
        System.out.println(detector.check(95, 50));
        System.out.println(detector.check(52, 50));
    }
}
