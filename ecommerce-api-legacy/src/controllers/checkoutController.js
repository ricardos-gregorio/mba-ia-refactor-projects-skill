const courseModel = require("../models/courseModel");
const userModel = require("../models/userModel");
const enrollmentModel = require("../models/enrollmentModel");
const paymentModel = require("../models/paymentModel");
const auditModel = require("../models/auditModel");
const { hashPassword } = require("../services/cryptoService");
const { processPayment } = require("../services/paymentService");

async function checkout(req, res, next) {
  try {
    const { usr, eml, pwd, c_id: courseId, card } = req.body;

    if (!usr || !eml || !courseId || !card) {
      return res.status(400).json({ error: "Bad Request" });
    }

    const dbApi = req.app.locals.dbApi;
    const course = await courseModel.findActiveCourse(dbApi, courseId);
    if (!course) {
      return res.status(404).json({ error: "Curso não encontrado" });
    }

    let user = await userModel.findUserByEmail(dbApi, eml);
    let userId = user ? user.id : null;

    if (!userId) {
      const passwordHash = hashPassword(pwd || "123456");
      userId = await userModel.createUser(dbApi, usr, eml, passwordHash);
    }

    const payment = processPayment(card, course.price);
    if (payment.status === "DENIED") {
      return res.status(400).json({ error: "Pagamento recusado" });
    }

    const enrollmentId = await enrollmentModel.createEnrollment(dbApi, userId, courseId);
    await paymentModel.createPayment(dbApi, enrollmentId, course.price, payment.status);
    await auditModel.logAction(dbApi, `Checkout curso ${courseId} por ${userId}`);

    return res.status(200).json({ msg: "Sucesso", enrollment_id: enrollmentId });
  } catch (error) {
    next(error);
  }
}

module.exports = { checkout };
