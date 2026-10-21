import "dotenv/config";
import express from "express";
import mongoose from "mongoose";

const PORT = process.env.PORT || 3000;
const DB_URL = process.env.DB_URL;

const app = express();

app.get("/", (req, res) => {
  res.json({ status: "ok" });
});

async function start() {
  try {
    await mongoose.connect(DB_URL);
    console.log("Connesso a MongoDB");

    app.listen(PORT, () => {
      console.log(`Server in ascolto sulla porta ${PORT}`);
    });
  } catch (error) {
    console.error("Errore all'avvio del server:", error.message);
    process.exit(1);
  }
}

start();
