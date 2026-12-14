"""Calculate the price after a percentage discount."""


def discounted_price(price, percent):
    discount = price * percent / 100
    return price + discount


def main():
    price = 80
    percent = 25
    print(f"Discounted price: {discounted_price(price, percent):.2f}")


if __name__ == "__main__":
    main()
