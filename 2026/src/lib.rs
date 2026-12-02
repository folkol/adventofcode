pub fn get_string(path: &str) -> String {
    std::fs::read_to_string(path).expect("Failed to read file")
}

pub fn get_numbers() -> Vec<i32> {
    get_string("inputs/day1.txt")
        .lines()
        .map(|line| line.parse::<i32>())
        .collect::<Result<Vec<_>, _>>()
        .expect("Failed to parse numbers")
}
