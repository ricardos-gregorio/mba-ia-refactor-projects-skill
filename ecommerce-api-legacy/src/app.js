const express = require("express");
const settings = require("./config/settings");
const { createDatabase, initDatabase } = require("./db/database");
const apiRoutes = require("./routes/index");
const errorHandler = require("./middlewares/errorHandler");

async function bootstrap() {
  const app = express();
  app.use(express.json());

  const dbApi = createDatabase();
  await initDatabase(dbApi);
  app.locals.dbApi = dbApi;

  app.use("/api", apiRoutes);
  app.use(errorHandler);

  app.listen(settings.port, () => {
    console.log(`Frankenstein LMS rodando na porta ${settings.port}...`);
  });
}

bootstrap().catch((error) => {
  console.error("Falha ao iniciar aplicação:", error);
  process.exit(1);
});
