import mongoose from "mongoose";
import app from "./src/app.js";

const PORT = process.env.PORT || 8080;
const DB_URL = process.env.DB_URL;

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
