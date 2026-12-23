class Solution {
public:
    vector<int> asteroidCollision(vector<int>& asteroids) {
        vector<int> st;

        for (int a : asteroids) {   // Step 1: har asteroid
            bool alive = true;

            while (alive && a < 0 && !st.empty() && st.back() > 0) {   // Step 2: sirf left-mover vs top ka right-mover takrate
                if (st.back() < -a)
                    st.pop_back();            // top chhota → top phata, a aage
                else if (st.back() == -a) {   // same size → dono phatte
                    st.pop_back();
                    alive = false;
                } else alive = false;   // a chhota → a phata
            }

            if (alive) st.push_back(a);   // Step 3: bacha to stack me
        }

        return st;
    }
};
