async function createEnrollment(dbApi, userId, courseId) {
  const result = await dbApi.run(
    "INSERT INTO enrollments (user_id, course_id) VALUES (?, ?)",
    [userId, courseId]
  );
  return result.lastID;
}

async function getEnrollmentsByCourse(dbApi, courseId) {
  return dbApi.all("SELECT * FROM enrollments WHERE course_id = ?", [courseId]);
}

module.exports = { createEnrollment, getEnrollmentsByCourse };
