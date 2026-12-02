# Browser Fetch Streaming (SSE), WebSockets & DOM Event Patterns

## Streaming Server-Sent Events (SSE) Over `fetch` POST
Native `EventSource` only supports `GET` requests without custom headers. For POST-based AI streaming APIs (`/v1/chat/completions`), read `response.body.getReader()` with `TextDecoder({ stream: true })`.

```js
export async function streamChatCompletion(url, body, onToken, signal) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ ...body, stream: true }),
    signal,
  });

  if (!response.ok || !response.body) {
    throw new Error(`Stream request failed: HTTP ${response.status}`);
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder("utf-8");
  let buffer = "";

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });

    const lines = buffer.split("\n");
    buffer = lines.pop() ?? "";
    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed.startsWith("data:") || trimmed === "data: [DONE]") continue;
      const chunk = JSON.parse(trimmed.slice(5));
      const token = chunk.choices?.[0]?.delta?.content;
      if (token) onToken(token);
    }
  }
}
```

## Event Delegation & Safe DOM Construction
Attach one listener on a stable container element using `event.target.closest(selector)` rather than binding listeners per row, and use `textContent` instead of `innerHTML` for untrusted user strings to eliminate XSS risks.

```js
document.querySelector("#task-list")?.addEventListener("click", (event) => {
  const btn = event.target instanceof Element ? event.target.closest("[data-delete-id]") : null;
  if (!btn) return;
  const id = btn.getAttribute("data-delete-id");
  if (id) btn.closest("li")?.remove();
});
```

## Web Workers & Structured Cloning
Offload CPU-heavy parsing or diff computation to a `new Worker(new URL("./parser.worker.js", import.meta.url), { type: "module" })` so the main UI thread stays at 60 FPS.
