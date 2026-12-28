impl Solution {
    pub fn is_anagram(s: String, t: String) -> bool  {
        if s.len() != t.len() {
            return false;
        }

        let mut map1 = HashMap::new();
        let mut map2 = HashMap::new();

        for c in s.chars() {
            *map1.entry(c).or_insert(0) += 1;
        }

        for c in t.chars() {
            *map2.entry(c).or_insert(0) += 1;
        }

        map1 == map2
    }
}

