import { readFileSync } from "node:fs";
import express from "express";
import cors from "cors";
import swaggerUi from "swagger-ui-express";
import YAML from "yaml";

import apiRouter from "./routes/index.js";
import { notFound, errorHandler } from "./middleware/errorHandler.js";

const openapiDocument = YAML.parse(
  readFileSync(new URL("../docs/openapi3.yaml", import.meta.url), "utf8"),
);

const app = express();

app.use(cors());
app.use(express.json());

app.use("/api-docs", swaggerUi.serve, swaggerUi.setup(openapiDocument));
app.use("/api/v1", apiRouter);

app.use(notFound);
app.use(errorHandler);

export default app;
