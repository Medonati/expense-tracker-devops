
import mongoose from "mongoose";

export const connectDB = async () => {
  const db = process.env.MONGO_URL;

  try {
    const { connection } = await mongoose.connect(db);

    console.log(`MongoDB Connected to ${connection.host}`);

    return connection;
  } catch (error) {
    console.error("MongoDB connection failed:", error.message);

    throw error;
  }
};
