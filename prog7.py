import sys

if len(sys.argv) < 2:
    print("Usage: python scores.py <score1> <score2> ...")
else:
    scores = [float(x) for x in sys.argv[1:]]

    total = sum(scores)

    average = total / len(scores)

    maximum = max(scores)
    minimum = min(scores)

    print("Scores:", scores)
    print("Sum:", total)
    print("Average:", average)
    print("Maximum Score:", maximum)
    print("Minimum Score:", minimum)
