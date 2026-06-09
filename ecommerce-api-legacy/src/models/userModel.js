async function findUserByEmail(dbApi, email) {
  return dbApi.get("SELECT id, name, email FROM users WHERE email = ?", [email]);
}

async function createUser(dbApi, name, email, passwordHash) {
  const result = await dbApi.run(
    "INSERT INTO users (name, email, pass) VALUES (?, ?, ?)",
    [name, email, passwordHash]
  );
  return result.lastID;
}

async function deleteUser(dbApi, userId) {
  await dbApi.run("DELETE FROM users WHERE id = ?", [userId]);
}

module.exports = { findUserByEmail, createUser, deleteUser };
