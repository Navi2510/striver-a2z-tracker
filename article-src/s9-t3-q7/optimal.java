import java.util.*;

class Solution {
    public int[] asteroidCollision(int[] asteroids) {
        Stack<Integer> st = new Stack<>();

        for (int a : asteroids) {   // Step 1: har asteroid
            boolean alive = true;

            while (alive && a < 0 && !st.isEmpty() && st.peek() > 0) {   // Step 2: sirf left-mover vs top ka right-mover takrate
                if (st.peek() < -a)
                    st.pop();                 // top chhota → top phata, a aage
                else if (st.peek() == -a) {   // same size → dono phatte
                    st.pop();
                    alive = false;
                } else alive = false;   // a chhota → a phata
            }

            if (alive) st.push(a);   // Step 3: bacha to stack me
        }

        int[] ans = new int[st.size()];
        for (int i = ans.length - 1; i >= 0; i--) ans[i] = st.pop();   // stack se answer (ulta order theek)
        return ans;
    }
}
