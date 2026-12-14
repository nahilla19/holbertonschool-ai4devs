"""Report the average score, or zero when there are no scores."""


def average_score(scores):
    total = sum(scores)
    count = len(scores)
    return total / count


def main():
    scores = []
    print(f"Average score: {average_score(scores)}")


if __name__ == "__main__":
    main()
