use aoc2026::get_string;

fn find_dist(a: char, b: char) -> usize {
    let waypoints = "roygbv";
    let i = waypoints.find(a).unwrap();
    let j = waypoints.find(b).unwrap();
    if i < j { j - i } else { j + 6 - i }
}

fn main() {
    let prog = get_string("inputs/day2.txt");

    let mut total_dist = 0;
    let mut c = 'r';
    for d in prog.chars() {
        total_dist += find_dist(c, d);
        c = d;
    }

    println!("{total_dist}");
}
