"""Calculate the price after a percentage discount."""


def discounted_price(price, percent):
    discount_rate = percent / 100
    discount = price * discount_rate
    return price + discount


def main():
    price = 80
    percent = 25
    label = "Discounted price"
    result = discounted_price(price, percent)
    print(f"{label}: {result:.2f}")


if __name__ == "__main__":
    main()
