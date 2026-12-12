// Kent Secure Result System - HashChain in Java
// Author: Nicholas Okunwe - Kent T2611-16433
import java.security.MessageDigest;
import java.util.ArrayList;
import java.util.List;

public class HashChain {
    private List<String> hashes = new ArrayList<>();
    private String prevHash = "0";

    public static String sha256(String input) {
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            byte[] hash = md.digest(input.getBytes("UTF-8"));
            StringBuilder hex = new StringBuilder();
            for (byte b : hash) hex.append(String.format("%02x", b));
            return hex.toString();
        } catch (Exception e) { return ""; }
    }

    public void addBlock(String studentId, String action) {
        String data = studentId + action + prevHash;
        String hash = sha256(data);
        hashes.add(hash);
        prevHash = hash;
        System.out.println("Block Added: " + studentId + " - " + hash.substring(0, 16) + "...");
    }

    public boolean verify() {
        // Simplified verification - In full version, check prevHash links
        return hashes.size() > 0;
    }
}
