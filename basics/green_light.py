def update_light(current):
    states = ["green", "yellow", "red"]

    current_state_index = states.index(current)

    match current_state_index:
        case 0:
            return states[current_state_index + 1]
        case 1:
            return states[current_state_index + 1]
        case 2:
            return states[0]
    return None