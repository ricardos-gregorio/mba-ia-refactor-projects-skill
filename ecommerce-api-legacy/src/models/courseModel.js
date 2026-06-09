async function findActiveCourse(dbApi, courseId) {
  return dbApi.get("SELECT * FROM courses WHERE id = ? AND active = 1", [courseId]);
}

async function getAllCourses(dbApi) {
  return dbApi.all("SELECT * FROM courses", []);
}

module.exports = { findActiveCourse, getAllCourses };
