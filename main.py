from pathlib import Path


PLAN = """Seven-Day Desk-Break Plan
Day 1 - Eyes / Mid-morning: Look far 20 sec; blink 10 times; trace a figure-8 with eyes, 3x each way; head still.
Day 2 - Neck / Before lunch: Sit tall; draw chin straight back 8x, hold 2 sec; tilt ear to shoulder 10 sec/side.
Day 3 - Shoulders / Mid-afternoon: Roll shoulders back/forward 8x each; squeeze shoulder blades together 5 sec, release; repeat 4x.
Day 4 - Back / After lunch: Feet flat; lift chest 3 sec, round upper back 3 sec; alternate 6x; sit tall 20 sec.
Day 5 - Hips/legs / Mid-morning: Stand by desk; march 30 sec; raise heels 8x; lift each knee 8x, comfortably.
Day 6 - Breathing / Mid-afternoon: Sit or stand; breathe in through nose 3 counts, out 4, for 8 rounds; shoulders relaxed.
Day 7 - Reset / End of day: Look far 20 sec; roll shoulders back 8x; draw chin back 6x, hold 2 sec; march 30 sec.
Safety: Move gently; breathe normally; never force a stretch or hold breath; stop if a move hurts. No neck cracking or deep backbends."""


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PLAN, encoding="utf-8")
    print(len(PLAN))


if __name__ == "__main__":
    main()
