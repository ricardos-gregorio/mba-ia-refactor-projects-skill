const courseModel = require("../models/courseModel");
const enrollmentModel = require("../models/enrollmentModel");
const paymentModel = require("../models/paymentModel");
const userModel = require("../models/userModel");

async function getFinancialReport(req, res, next) {
  try {
    const dbApi = req.app.locals.dbApi;
    const courses = await courseModel.getAllCourses(dbApi);
    const report = [];

    for (const course of courses) {
      const courseData = { course: course.title, revenue: 0, students: [] };
      const enrollments = await enrollmentModel.getEnrollmentsByCourse(dbApi, course.id);

      for (const enrollment of enrollments) {
        const user = await dbApi.get("SELECT name, email FROM users WHERE id = ?", [
          enrollment.user_id,
        ]);
        const payment = await paymentModel.getPaymentByEnrollment(dbApi, enrollment.id);

        if (payment && payment.status === "PAID") {
          courseData.revenue += payment.amount;
        }

        courseData.students.push({
          student: user ? user.name : "Unknown",
          paid: payment ? payment.amount : 0,
        });
      }

      report.push(courseData);
    }

    return res.json(report);
  } catch (error) {
    next(error);
  }
}

async function deleteUser(req, res, next) {
  try {
    const dbApi = req.app.locals.dbApi;
    await userModel.deleteUser(dbApi, req.params.id);
    return res.json({
      message: "Usuário deletado. Matrículas e pagamentos devem ser tratados em cascade futuro.",
    });
  } catch (error) {
    next(error);
  }
}

module.exports = { getFinancialReport, deleteUser };
