class Solution {
    public boolean isIsomorphic(String s, String t) {
        int[] lastS = new int[256], lastT = new int[256];   // har char ki last position (+1), 0 = kabhi nahi dikha

        for (int i = 0; i < s.length(); i++) {   // Step 1: dono saath chalo
            char a = s.charAt(i), b = t.charAt(i);

            if (lastS[a] != lastT[b]) return false;   // Step 2: history alag → pattern alag

            lastS[a] = i + 1;   // Step 3: dono ki last position update
            lastT[b] = i + 1;
        }

        return true;
    }
}
