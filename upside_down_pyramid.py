def print_upside_down_pyramid(rows: int) -> None:
    """Print an upside-down pyramid of stars with the given number of rows."""
    for i in range(rows, 0, -1):
        spaces = rows - i
        stars = 2 * i - 1
        print(' ' * spaces + '*' * stars)


if __name__ == '__main__':
    rows = 5
    print(f'Upside-down pyramid with {rows} rows:')
    print_upside_down_pyramid(rows)
