class Solution {
    public boolean isIsomorphic(String s, String t) {
        int[] lastS = new int[256], lastT = new int[256];   // last position (+1) of each char
        for (int i = 0; i < s.length(); i++) {
            char a = s.charAt(i), b = t.charAt(i);
            if (lastS[a] != lastT[b]) return false;   // their histories differ
            lastS[a] = i + 1;                         // +1 so that 0 means "never seen"
            lastT[b] = i + 1;
        }
        return true;
    }
}
