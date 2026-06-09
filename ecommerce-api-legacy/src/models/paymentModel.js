async function createPayment(dbApi, enrollmentId, amount, status) {
  await dbApi.run(
    "INSERT INTO payments (enrollment_id, amount, status) VALUES (?, ?, ?)",
    [enrollmentId, amount, status]
  );
}

async function getPaymentByEnrollment(dbApi, enrollmentId) {
  return dbApi.get(
    "SELECT amount, status FROM payments WHERE enrollment_id = ?",
    [enrollmentId]
  );
}

module.exports = { createPayment, getPaymentByEnrollment };
