from fractions import Fraction


def up(value):
    return value + (value + 1) // 2


def down(value):
    return (value + 1) // 2


def iterate(step, value, count):
    for _ in range(count):
        value = step(value)
    return value


def check(condition, case):
    if not condition:
        raise ArithmeticError(case)


def main():
    for value in range(7, 10_001):
        first = down(value)
        second = up(first)
        check(value < 2 * first + 1 and first < second < value, ('gap', value))
        check(8 * up(second) >= 9 * value, ('recovery', value))
    print('Gap and recovery inequalities for integers 7 through 10000.')

    first = iterate(up, 1, 6)
    second = iterate(up, 2, 2 * first)
    check(first == 18 and second > 2 * first, ('tail intersections', first, second))
    print(f'Tail intersections U^6(1) = {first} and U^{2 * first}(2) = {second}.')

    omissions = (7, 15, 31, 63, 127, 255, 511, 1023)
    orbit_states, transitions = 0, 0
    for start in range(1, 129):
        states = {(start, 0, 0)}
        for time in range(25):
            next_states = set()
            three_blocks = time // 3
            up_power, two_power = 3**time, 2**time
            count_bound = sum(omission * two_power <= (start + 1) * up_power
                              for omission in omissions)
            for value, down_count, last_omission in states:
                check(down_count <= min((time + 2) // 3, count_bound), ('count', start, time, value))
                normalized = Fraction(value * 3**down_count * two_power, up_power)
                check(normalized >= start, ('multiplicative bound', start, time, value))
                check(2 * value * 8**three_blocks >= start * 9**three_blocks,
                      ('block bound', start, time, value))
                orbit_states += 1
                if time == 24:
                    continue
                choices = [(up(value), down_count, last_omission)]
                if value in omissions:
                    check(value > last_omission, ('down starting values', start, time, value))
                    choices.append((down(value), down_count + 1, value))
                for successor, count, last in choices:
                    next_normalized = Fraction(successor * 3**count * 2 * two_power, 3 * up_power)
                    check(normalized <= next_normalized <= normalized * Fraction(value + 1, value),
                          ('normalized step', start, time, value, successor))
                    next_states.add((successor, count, last))
                    transitions += 1
            states = next_states
    print(f'Orbit and count inequalities on {orbit_states} reachable states.')
    print(f'Normalized step inequalities on {transitions} transitions.')
    print(f'Finite domain uses omissions {omissions}, starts 1 through 128, and times 0 through 24.')


if __name__ == '__main__':
    main()
