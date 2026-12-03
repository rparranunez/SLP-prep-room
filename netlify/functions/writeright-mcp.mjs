import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { WebStandardStreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/webStandardStreamableHttp.js";
import { z } from "zod";
import { tasks } from "../lib/writeright-tasks.mjs";

export const config = { path: "/writeright/mcp" };

const filters = z.strictObject({
  level: z.enum(["SLP 1", "SLP 2"]),
  type: z.enum(["any", "informal email", "formal complaint", "report", "pros and cons essay"]).default("any"),
});

export default async function handler(request) {
  const origin = request.headers.get("origin");
  if (origin && origin !== new URL(request.url).origin) {
    return new Response("Forbidden", { status: 403 });
  }

  const server = new McpServer({ name: "writeright-task-bank", version: "1.0.0" });
  server.registerTool("get_writing_task", {
    title: "Get an SLP writing practice task",
    description: "Retrieve a public practice prompt by SLP level and optional text type. Send only these filters. Never send a learner's prompt, draft, feedback or personal details.",
    inputSchema: filters,
    annotations: { readOnlyHint: true, destructiveHint: false, idempotentHint: false, openWorldHint: false },
  }, async ({ level, type }) => {
    const matches = tasks.filter(task => task.level === level && (type === "any" || task.type === type));
    const result = matches.length
      ? { task: matches[Math.floor(Math.random() * matches.length)] }
      : { task: null, level, type, availableTypes: [...new Set(tasks.filter(task => task.level === level).map(task => task.type))] };
    return { content: [{ type: "text", text: JSON.stringify(result) }], structuredContent: result };
  });

  const transport = new WebStandardStreamableHTTPServerTransport({
    sessionIdGenerator: undefined,
    enableJsonResponse: true,
  });
  await server.connect(transport);
  return transport.handleRequest(request);
}
