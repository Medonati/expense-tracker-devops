
import app from "./app.js";
import { connectDB } from "./DB/Database.js";

const port = process.env.PORT || 3000;
const retryDelay = 5000;

// Start the HTTP server independently of MongoDB.
app.listen(port, () => {
  console.log(`Server is listening on port ${port}`);
});

// Retry MongoDB connection until successful.
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

const startDatabase = async () => {
  while (true) {
    try {
      await connectDB();
      console.log("Database connection established successfully.");
      break;
    } catch (error) {
      console.error("MongoDB connection attempt failed:", error.message);
      console.log("Retrying MongoDB connection in 5 seconds...");

      await sleep(retryDelay);
    }
  }
};

startDatabase();
