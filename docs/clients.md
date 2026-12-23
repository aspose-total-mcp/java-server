# Connect an MCP client

Use your deployed endpoint. For the README's local launch:

| Scope | URL |
| --- | --- |
| Total (Words + TeX + Cells) | `http://127.0.0.1:8080/total/java/mcp/v1/streamable-http` |
| Words | `http://127.0.0.1:8080/words/java/mcp/v1/streamable-http` |
| TeX | `http://127.0.0.1:8080/tex/java/mcp/v1/streamable-http` |
| Cells | `http://127.0.0.1:8080/cells/java/mcp/v1/streamable-http` |

All four endpoints are served by one engine process. Total initializes as `aspose-total-java-mcp`. Its tools allow Words, TeX, and Cells for Java only. Omit `product_id` to query all three members; pass `aspose.words`, `aspose.tex`, or `aspose.cells` to select one. `aspose.total` is the endpoint identity, not an ingestible product or a valid member filter. Results are returned by product rather than treating the corpora as one product.

## VS Code Copilot

Add to `.vscode/mcp.json`:

```json
{
  "servers": {
    "total-java": {
      "type": "http",
      "url": "https://YOUR_MCP_HOST/total/java/mcp/v1/streamable-http"
    }
  }
}
```

Replace the host and configure authentication using your client's supported credential mechanism. Start the entry via **MCP: List Servers** and enable its tools in Agent mode. No custom Total agent is bundled; adding an MCP server does not create an agent-picker entry.

After ingestion, ask product-specific questions and inspect tool calls and citations. Initialization and tool discovery confirm protocol connectivity, not published corpus quality. Other MCP clients may use a `mcpServers` configuration object; consult their HTTP transport documentation.

## Existing client compatibility

The Total URL and server identity stay unchanged. Unfiltered responses now contain three `results_by_product` groups in Words, TeX, Cells order; clients must not assume exactly two. Explicit selection of a member returns the normal single-product response. Other products, `aspose.total` as a member filter, and non-Java languages remain invalid.

Gateway authentication, if configured, is separate from the engine's admin API key. Validate both Total fan-out and Cells-only retrieval against published data after deployment. For Java code generation with Cells only, the [Cells/Java Copilot agent](https://github.com/aspose-cells-mcp/java-client-copilot-agent) targets the Cells endpoint.
