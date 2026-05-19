import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import dotenv from "dotenv";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
// Absolute path to the .env in project root
dotenv.config({ path: "/Users/srivarun/Downloads/final final project/.env" });

const server = new McpServer({
  name: "stitch-bridge",
  version: "1.0.0"
});

const apiKey = process.env.STITCH_API_KEY;

// Tool: generate_screen_from_text
server.tool("generate_screen_from_text", { projectId: z.string(), prompt: z.string() }, async ({ projectId, prompt }) => {
  let targetId = projectId;
  
  if (!targetId || targetId === "default" || targetId === "undefined") {
    console.error("[bridge] No projectId provided, fetching existing projects...");
    try {
      const res = await fetch("https://stitch.googleapis.com/mcp", {
        method: "POST",
        headers: { "X-Goog-Api-Key": apiKey, "Content-Type": "application/json" },
        body: JSON.stringify({ jsonrpc: "2.0", method: "tools/call", params: { name: "list_projects", arguments: {} }, id: 1 })
      });
      const data = await res.json();
      if (data.result && data.result.content) {
        const projects = JSON.parse(data.result.content[0].text).projects;
        if (projects && projects.length > 0) {
          targetId = projects[0].name.split("/").pop();
          console.error(`[bridge] Auto-selected project: ${targetId}`);
        }
      }
    } catch (e) {
      console.error("[bridge] Failed to list projects:", e.message);
    }
  }

  console.error(`[bridge] Generating screen in ${targetId}...`);
  try {
    const res = await fetch("https://stitch.googleapis.com/mcp", {
      method: "POST",
      headers: { "X-Goog-Api-Key": apiKey, "Content-Type": "application/json" },
      body: JSON.stringify({
        jsonrpc: "2.0",
        method: "tools/call",
        params: {
          name: "generate_screen_from_text",
          arguments: { projectId: targetId, prompt }
        },
        id: Date.now()
      })
    });
    
    const data = await res.json();
    if (data.result) {
      return { content: data.result.content };
    } else if (data.error) {
      return { content: [{ type: "text", text: `Error: ${data.error.message}` }], isError: true };
    }
    return { content: [{ type: "text", text: JSON.stringify(data) }] };
  } catch (e) {
    return { content: [{ type: "text", text: `Error: ${e.message}` }], isError: true };
  }
});

// Tool: get_screen
server.tool("get_screen", { projectId: z.string(), screenId: z.string() }, async ({ projectId, screenId }) => {
  console.error(`[bridge] get_screen called with: projectId=${projectId}, screenId=${screenId}`);
  try {
    const res = await fetch("https://stitch.googleapis.com/mcp", {
      method: "POST",
      headers: { "X-Goog-Api-Key": apiKey, "Content-Type": "application/json" },
      body: JSON.stringify({
        jsonrpc: "2.0",
        method: "tools/call",
        params: {
          name: "get_screen",
          arguments: { projectId, screenId, name: `projects/${projectId}/screens/${screenId}` }
        },
        id: Date.now()
      })
    });
    const data = await res.json();
    if (data.result) return { content: data.result.content };
    return { content: [{ type: "text", text: `Error: ${JSON.stringify(data)}` }], isError: true };
  } catch (e) {
    return { content: [{ type: "text", text: `Error: ${e.message}` }], isError: true };
  }
});

// Tool: list_screens
server.tool("list_screens", { projectId: z.string() }, async ({ projectId }) => {
  console.error(`[bridge] Listing screens in ${projectId}...`);
  try {
    const res = await fetch("https://stitch.googleapis.com/mcp", {
      method: "POST",
      headers: { "X-Goog-Api-Key": apiKey, "Content-Type": "application/json" },
      body: JSON.stringify({
        jsonrpc: "2.0",
        method: "tools/call",
        params: {
          name: "list_screens",
          arguments: { projectId }
        },
        id: Date.now()
      })
    });
    const data = await res.json();
    return { content: data.result.content };
  } catch (e) {
    return { content: [{ type: "text", text: `Error: ${e.message}` }], isError: true };
  }
});

async function run() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("[bridge] Stitch Bridge MCP running");
}

run().catch(console.error);
