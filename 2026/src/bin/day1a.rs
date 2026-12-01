use itertools::Itertools;

fn main() {
    let numbers = aoc2026::get_numbers();
    let top_three = numbers
        .iter()
        .counts()
        .into_iter()
        .sorted_by_key(|(_, count)| std::cmp::Reverse(*count))
        .take(3)
        .map(|(k, _)| *k)
        .collect::<Vec<_>>();
    let [a, b, c] = top_three.as_slice() else {
        panic!("expected at least three numbers");
    };
    println!("{:?}", a * b * c);
}
