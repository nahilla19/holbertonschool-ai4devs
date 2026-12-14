// Calculate the price after a percentage discount.
function discountedPrice(price, percent) {
  const discountRate = percent / 100;
  const discount = price * discountRate;
  return price - discount;
}

function main() {
  const price = 80;
  const percent = 25;
  const label = "Discounted price";
  const result = discountedPrice(price, percent);
  const formatted = result.toFixed(2);
  console.log(`${label}: ${formatted}`);
}

main();
