import java.util.*;

class Solution {
    public int[] asteroidCollision(int[] asteroids) {
        Stack<Integer> st = new Stack<>();
        for (int a : asteroids) {
            boolean alive = true;
            while (alive && a < 0 && !st.isEmpty() && st.peek() > 0) {   // only right-mover vs left-mover collide
                if (st.peek() < -a) st.pop();              // top explodes, a keeps going
                else if (st.peek() == -a) { st.pop(); alive = false; }   // both explode
                else alive = false;                        // a explodes
            }
            if (alive) st.push(a);
        }
        int[] ans = new int[st.size()];
        for (int i = ans.length - 1; i >= 0; i--) ans[i] = st.pop();
        return ans;
    }
}
