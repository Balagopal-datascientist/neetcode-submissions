impl Solution {
    pub fn has_duplicate(nums: Vec<i32>) -> bool {
        use std::collections::HashSet;

        let mut num_set = HashSet::new();
        for i in &nums{
            if num_set.contains(&i){
                return true;
            }
            num_set.insert(i);
        }
        return false;

    }
}
