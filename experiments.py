"""Two synthetic exercises using published observations. No device or firmware."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Event:
    tick: int
    kind: str


def visible_draws(events, picture_tick):
    """Select draws observed by this tick, preserving order within a tick."""
    seen = []
    previous = -1
    for event in events:
        if type(event.tick) is not int or event.tick < previous:
            raise ValueError("Ticks must be nonnegative and ordered inside one run")
        if event.kind == "draw" and event.tick <= picture_tick:
            seen.append(event.tick)
        previous = event.tick
    return tuple(seen)


def row_offsets(stride, rows):
    """Return row starts relative to one plane's origin, in bytes."""
    if type(rows) is not int or type(stride) is not int or min(rows, stride) <= 0:
        raise ValueError("Use positive integer dimensions")
    return tuple(row * stride for row in range(rows))


def main():
    print("F28 · playback timing / synthetic event sequence")
    events = [Event(1871, "draw"), Event(1889, "picture"), Event(1905, "draw")]
    print("At picture tick 1889", visible_draws(events, 1889))
    print("At later tick 1905  ", visible_draws(events, 1905))
    print("\nF31 · preview / first three relative row starts in bytes")
    for mode, strides in [(1, (640, 320)), (2, (1280, 1280))]:
        print(f"Selector 3, mode {mode}", *(row_offsets(n, 3) for n in strides))


if __name__ == "__main__":
    main()
