import { StitchProxy } from "@google/stitch-sdk";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import dotenv from "dotenv";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
dotenv.config({ path: path.join(__dirname, "../../../../../.env") });

async function run() {
  const apiKey = process.env.STITCH_API_KEY;
  if (!apiKey) {
    console.error("STITCH_API_KEY not found in .env");
    process.exit(1);
  }

  const proxy = new StitchProxy({
    apiKey,
    name: "stitch",
    version: "1.0.0"
  });

  const transport = new StdioServerTransport();
  await proxy.start(transport);
}

run().catch((error) => {
  console.error("Fatal error running StitchProxy:", error);
  process.exit(1);
});
