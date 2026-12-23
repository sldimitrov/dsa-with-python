def number(lines):
    print("lines", lines)

    if not lines:
        return []

    line_with_numbers = []

    for index, line in enumerate(lines):
        current_line = f"{index + 1}: {line}"
        line_with_numbers.append(current_line)

    return line_with_numbers