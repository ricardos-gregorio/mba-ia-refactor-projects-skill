const settings = require("../config/settings");

function processPayment(cardNumber, amount) {
  if (!cardNumber || !cardNumber.startsWith("4")) {
    return { status: "DENIED", amount };
  }
  return { status: "PAID", amount, gateway: settings.paymentGatewayKey ? "configured" : "mock" };
}

module.exports = { processPayment };
