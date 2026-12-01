pub fn get_numbers() -> Vec<i32> {
    std::fs::read_to_string("inputs/day1.txt")
        .expect("Failed to read file")
        .lines()
        .map(|line| line.parse::<i32>())
        .collect::<Result<Vec<_>, _>>()
        .expect("Failed to parse numbers")
}
