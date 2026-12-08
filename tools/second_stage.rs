//! Independent modular certificate for the scaled two-stage exterior tower.
//! Compile with `rustc --edition=2021 -D warnings -C overflow-checks=yes tools/second_stage.rs`.
//! Raw binary words act on basis columns. Alternating sums are evaluated one
//! subset at a time, ordered by their last factor. No list of permutations is used.
//! The complex-algebra lower bound follows because the matrices have integer
//! entries and a nonzero residue cannot be the reduction of a zero integer.
//! The interpretation as a surviving window in a continued tower uses
//! the paper's persistence of two adjacent second-stage blocks.

const PRIME: i32 = 1009;
const DIM: usize = 3;
const WEDGES: [[u8; 4]; 8] = [
    [0, 1, 2, 3],
    [0, 1, 2, 7],
    [0, 1, 3, 4],
    [0, 1, 3, 5],
    [0, 2, 3, 5],
    [1, 2, 3, 5],
    [0, 1, 2, 8],
    [0, 1, 2, 9],
];
const PACKETS: [(usize, usize); 6] = [(0, 0), (2, 5), (4, 0), (3, 5), (7, 1), (4, 6)];
const BLOCK_LEN: usize = 4 * 4 * 2 * 6;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
struct Matrix([[i32; DIM]; DIM]);

impl Matrix {
    const ZERO: Self = Self([[0; DIM]; DIM]);

    fn diagonal(entries: [i32; DIM]) -> Self {
        let mut result = Self::ZERO;
        for (i, entry) in entries.into_iter().enumerate() {
            result.0[i][i] = entry;
        }
        result
    }

    fn unit(row: usize, column: usize) -> Self {
        let mut result = Self::ZERO;
        result.0[row][column] = 1;
        result
    }

    fn times(self, right: Self) -> Self {
        let mut result = Self::ZERO;
        for (i, row) in result.0.iter_mut().enumerate() {
            for (j, entry) in row.iter_mut().enumerate() {
                let sum: i32 = (0..DIM).map(|k| self.0[i][k] * right.0[k][j]).sum();
                *entry = sum % PRIME;
            }
        }
        result
    }

    fn add_signed(&mut self, other: Self, sign: i32) {
        for (row, other_row) in self.0.iter_mut().zip(other.0) {
            for (entry, term) in row.iter_mut().zip(other_row) {
                *entry = (*entry + sign * term).rem_euclid(PRIME);
            }
        }
    }
}

#[derive(Clone, Copy)]
struct Views {
    full: Matrix,
    first_removed: Matrix,
    last_removed: Matrix,
}

impl Views {
    const ZERO: Self = Self::uniform(Matrix::ZERO);

    const fn uniform(matrix: Matrix) -> Self {
        Self {
            full: matrix,
            first_removed: matrix,
            last_removed: matrix,
        }
    }

    fn followed_by(self, right: Self) -> Self {
        Self {
            full: self.full.times(right.full),
            first_removed: self.first_removed.times(right.full),
            last_removed: self.full.times(right.last_removed),
        }
    }

    fn add_signed(&mut self, other: Self, sign: i32) {
        self.full.add_signed(other.full, sign);
        self.first_removed.add_signed(other.first_removed, sign);
        self.last_removed.add_signed(other.last_removed, sign);
    }
}

/// Position zero is the rightmost printed bit, hence the first operator to act.
fn word_action(label: u8, first_position: u32, end_position: u32) -> Matrix {
    let mut result = Matrix::ZERO;
    for column in 0..DIM {
        let mut row = column;
        let mut weight = 1;
        for bit in first_position..end_position {
            if label & (1 << bit) == 0 {
                weight = weight * (row as i32 + 1) % PRIME;
            } else {
                row = (row + 1) % DIM;
            }
        }
        result.0[row][column] = weight;
    }
    result
}

fn word(label: u8) -> Views {
    Views {
        full: word_action(label, 0, 4),
        first_removed: if label & 8 != 0 {
            word_action(label, 0, 3)
        } else {
            Matrix::ZERO
        },
        last_removed: if label & 1 != 0 {
            word_action(label, 1, 4)
        } else {
            Matrix::ZERO
        },
    }
}

/// Appending index j creates one inversion for every greater index already present.
fn alternating<const N: usize>(factors: [Views; N]) -> Views {
    let mut partial = vec![Views::ZERO; 1 << N];
    for (j, factor) in factors.iter().enumerate() {
        partial[1 << j] = *factor;
    }
    for mask in 1usize..partial.len() {
        if mask.is_power_of_two() {
            continue;
        }
        let mut sum = Views::ZERO;
        for (j, factor) in factors.iter().enumerate() {
            let bit = 1 << j;
            if mask & bit != 0 {
                let prefix = mask ^ bit;
                let sign = if (prefix >> (j + 1)).count_ones() % 2 == 0 {
                    1
                } else {
                    -1
                };
                sum.add_signed(partial[prefix].followed_by(*factor), sign);
            }
        }
        partial[mask] = sum;
    }
    partial[partial.len() - 1]
}

fn verify_identity() {
    let a = Views::uniform(Matrix::unit(0, 1));
    let b = Views::uniform(Matrix::unit(1, 0));
    assert_eq!(
        alternating([a, b]).full,
        Matrix::diagonal([1, PRIME - 1, 0])
    );

    let mut sets = 0;
    for mask in 0u16..(1 << (DIM * DIM)) {
        if mask.count_ones() == 6 {
            let mut labels = (0..DIM * DIM).filter(|i| mask & (1 << i) != 0);
            let units = std::array::from_fn::<_, 6, _>(|_| {
                let i = labels.next().unwrap();
                Views::uniform(Matrix::unit(i / DIM, i % DIM))
            });
            assert_eq!(alternating(units).full, Matrix::ZERO, "unit set {mask}");
            sets += 1;
        }
    }
    // On matrix units each signed entry has absolute value at most 6! < PRIME.
    // Thus residue zero proves integer zero. Repeated units cancel by
    // alternation; multilinearity extends the 84 checks to all complex inputs.
    assert_eq!(sets, 84);
}

/// Count raw bits in each block met by this half-open window. A complete block
/// supplies six consecutive alternating slots of 32 bits, independently of the input.
fn offsets_without_complete_block(length: usize) -> Vec<usize> {
    (0..BLOCK_LEN)
        .filter(|&start| {
            let mut occupied = vec![0; (start + length) / BLOCK_LEN + 1];
            for raw_bit in start..start + length {
                occupied[raw_bit / BLOCK_LEN] += 1;
            }
            !occupied.contains(&BLOCK_LEN)
        })
        .collect()
}

fn main() {
    verify_identity();
    assert_eq!(offsets_without_complete_block(382), [1]);
    assert!(offsets_without_complete_block(383).is_empty());

    let wedges = WEDGES.map(|labels| alternating(labels.map(word)));
    let choice = PACKETS.map(|(i, j)| wedges[i].followed_by(wedges[j]));
    let block = alternating(choice);
    assert_eq!(block.full, Matrix::ZERO);
    let product = block.first_removed.times(block.last_removed);
    let cases = [
        ("first bit removed", block.first_removed, [941, 104, 490]),
        ("last bit removed", block.last_removed, [484, 531, 935]),
        ("382-bit product", product, [385, 738, 64]),
    ];
    for (label, matrix, expected) in cases {
        assert_eq!(matrix, Matrix::diagonal(expected), "{label}");
        println!("{label}: {matrix:?} modulo {PRIME}");
    }
    println!("Six-fold identity: all 84 distinct matrix-unit sets vanish.");
    println!("Window alignment: 382 misses only offset 1; 383 covers all 192 offsets.");
}
