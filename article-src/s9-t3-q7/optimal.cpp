class Solution {
public:
    vector<int> asteroidCollision(vector<int>& asteroids) {
        vector<int> st;                                    // vector used as a stack
        for (int a : asteroids) {
            bool alive = true;
            while (alive && a < 0 && !st.empty() && st.back() > 0) {   // only right-mover vs left-mover collide
                if (st.back() < -a) st.pop_back();         // top explodes, a keeps going
                else if (st.back() == -a) { st.pop_back(); alive = false; }   // both explode
                else alive = false;                        // a explodes
            }
            if (alive) st.push_back(a);
        }
        return st;
    }
};
