use std::{env, io, io::Write};

#[derive(Debug, PartialEq)]
enum Roots {
    All,
    Finite(Vec<f64>),
}

fn discriminant(a: f64, b: f64, c: f64) -> f64 {
    b * b - 4.0 * a * c
}

fn solve(a: f64, b: f64, c: f64) -> Roots {
    if a == 0.0 && b == 0.0 && c == 0.0 {
        return Roots::All;
    }

    // Сначала решаем уравнение для t = x².
    let values = if a == 0.0 {
        if b == 0.0 { vec![] } else { vec![-c / b] }
    } else {
        let d = discriminant(a, b, c);
        if d < 0.0 {
            vec![]
        } else if d == 0.0 {
            vec![-b / (2.0 * a)]
        } else {
            vec![(-b + d.sqrt()) / (2.0 * a), (-b - d.sqrt()) / (2.0 * a)]
        }
    };

    let mut roots = Vec::new();
    for t in values {
        if t == 0.0 {
            roots.push(0.0);
        } else if t > 0.0 {
            roots.extend([-t.sqrt(), t.sqrt()]);
        }
    }
    roots.sort_by(f64::total_cmp);
    roots.dedup();
    Roots::Finite(roots)
}

fn parse_coefficient(value: &str) -> Option<f64> {
    value.trim().parse::<f64>().ok().filter(|x| x.is_finite())
}

fn read_coefficient(argument: Option<String>, name: &str) -> io::Result<f64> {
    if let Some(value) = argument.as_deref().and_then(parse_coefficient) {
        return Ok(value);
    }
    loop {
        print!("Введите коэффициент {name}: ");
        io::stdout().flush()?;
        let mut line = String::new();
        if io::stdin().read_line(&mut line)? == 0 {
            return Err(io::Error::new(io::ErrorKind::UnexpectedEof, "Коэффициент не введён"));
        }
        if let Some(value) = parse_coefficient(&line) {
            return Ok(value);
        }
    }
}

macro_rules! print_roots {
    ($result:expr) => {
        match $result {
            Roots::All => println!("Корень - любое число"),
            Roots::Finite(roots) if roots.is_empty() => println!("Нет действительных корней"),
            Roots::Finite(roots) => println!("Корни: {roots:?}"),
        }
    };
}

fn main() -> io::Result<()> {
    let mut args = env::args().skip(1);
    let a = read_coefficient(args.next(), "A")?;
    let b = read_coefficient(args.next(), "B")?;
    let c = read_coefficient(args.next(), "C")?;
    if a != 0.0 {
        println!("Дискриминант: {}", discriminant(a, b, c));
    }
    print_roots!(solve(a, b, c));
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn four_real_roots() {
        assert_eq!(solve(1.0, -5.0, 4.0), Roots::Finite(vec![-2.0, -1.0, 1.0, 2.0]));
    }

    #[test]
    fn zero_is_listed_once() {
        assert_eq!(solve(1.0, -4.0, 0.0), Roots::Finite(vec![-2.0, 0.0, 2.0]));
    }

    #[test]
    fn negative_discriminant_has_no_real_roots() {
        assert_eq!(solve(1.0, 0.0, 4.0), Roots::Finite(vec![]));
    }

    #[test]
    fn handles_degenerate_equations() {
        assert_eq!(solve(0.0, 1.0, -4.0), Roots::Finite(vec![-2.0, 2.0]));
        assert_eq!(solve(0.0, 0.0, 1.0), Roots::Finite(vec![]));
        assert_eq!(solve(0.0, 0.0, 0.0), Roots::All);
    }
}
