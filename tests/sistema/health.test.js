import request from "supertest";
import app from "../../src/app.js";

describe("Sistema – scheletro del backend", () => {
  test("GET /api/v1/health risponde 200 con stato ok", async () => {
    const res = await request(app).get("/api/v1/health");

    expect(res.status).toBe(200);
    expect(res.body).toEqual({ status: "ok" });
  });

  test("un percorso inesistente risponde 404 nel formato degli errori", async () => {
    const res = await request(app).get("/api/v1/percorso-inesistente");

    expect(res.status).toBe(404);
    expect(res.body).toEqual({
      error: "not_found",
      message: expect.any(String),
    });
  });

  test("un corpo JSON malformato risponde 400 nel formato degli errori", async () => {
    const res = await request(app)
      .post("/api/v1/health")
      .set("Content-Type", "application/json")
      .send("{ non valido");

    expect(res.status).toBe(400);
    expect(res.body).toEqual({
      error: "bad_request",
      message: expect.any(String),
    });
  });

  test("GET /api-docs/ serve la Swagger UI", async () => {
    const res = await request(app).get("/api-docs/");

    expect(res.status).toBe(200);
    expect(res.text).toContain("swagger-ui");
  });
});
