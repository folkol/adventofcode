use aoc2026::get_string;
use itertools::Itertools;

fn find_dist(a: char, b: char) -> usize {
    let waypoints = "roygbv";
    let i = waypoints.find(a).unwrap();
    let j = waypoints.find(b).unwrap();
    if i < j { j - i } else { j + 6 - i }
}

fn preference_order(c: char) -> Vec<char> {
    let waypoints = "roygbv";
    let i = waypoints.find(c).unwrap();
    let mut result = Vec::new();
    for offset in 0..6 {
        let idx = (i + 6 - offset) % 6;
        result.push(waypoints.as_bytes()[idx] as char);
    }
    result
}

fn main() {
    let prog = get_string("inputs/day2.txt");

    let mut counts = prog.chars().counts();
    let mut distance = 0;
    let mut c = 'r';
    while !counts.is_empty() {
        for d in preference_order(c) {
            if let Some(count) = counts.get_mut(&d) {
                distance += find_dist(c, d);
                *count -= 1;
                if *count == 0 {
                    counts.remove(&d);
                }
                c = d;
                break;
            }
        }
    }

    println!("{distance}");
}
