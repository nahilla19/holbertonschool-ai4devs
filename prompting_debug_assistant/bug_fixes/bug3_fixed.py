"""Report the average score, or zero when there are no scores."""


def average_score(scores):
    total = 0
    for score in scores:
        total += score
    count = len(scores)
    if count == 0:
        return 0
    return total / count


def main():
    scores = []
    label = "Average score"
    result = average_score(scores)
    print(f"{label}: {result}")


if __name__ == "__main__":
    main()
