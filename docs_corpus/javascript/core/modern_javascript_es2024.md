# JavaScript ES2024+ Core Syntax, Async & Modules

## Modern Bindings, Destructuring & Optional Chaining
Prefer `const` by default and `let` only for reassignment. Combine destructuring, nullish coalescing (`??`), and optional chaining (`?.`) to handle nested payloads safely without mutating inputs.

```js
export function normalizeConfig(raw = {}) {
  const {
    baseUrl = "http://localhost:8000",
    retries = 3,
    headers: { authorization = null } = {},
  } = raw;

  const timeoutMs = raw?.timeoutMs ?? 5000;
  return { baseUrl, retries, authorization, timeoutMs };
}
```

## Promises, `async`/`await` & Concurrent Patterns
Use `Promise.all` for fail-fast concurrency, `Promise.allSettled` when partial failures must be reported, and `AbortController` to cancel slow `fetch` requests deterministically.

```js
export async function fetchMultipleWithTimeout(urls, timeoutMs = 4000) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);

  try {
    const tasks = urls.map(async (url) => {
      const response = await fetch(url, { signal: controller.signal });
      if (!response.ok) {
        throw new Error(`HTTP ${response.status} for ${url}`);
      }
      return response.json();
    });
    return await Promise.allSettled(tasks);
  } finally {
    clearTimeout(timer);
  }
}
```

## ES2024 Immutable Array Methods & `Object.groupBy`
Modern JavaScript provides non-mutating array helpers (`toSorted`, `toReversed`, `toSpliced`, `with`) and `Object.groupBy` / `Map.groupBy`, ideal for functional state updates in frontend frameworks.

```js
const items = [
  { id: 1, stack: "go", priority: 2 },
  { id: 2, stack: "php", priority: 1 },
  { id: 3, stack: "go", priority: 3 },
];

const sortedByPriority = items.toSorted((a, b) => a.priority - b.priority);
const updatedSecond = items.with(1, { ...items[1], priority: 5 });
const grouped = Object.groupBy(items, (item) => item.stack);
```

## Closures, Lexical Scope & Debounce/Throttle
Closures retain lexical references to outer variables even after the outer function returns. Use them for encapsulation, memoization, and rate-limited event handlers.

```js
export function createDebouncedFn(fn, delayMs = 250) {
  let timerId = null;
  return (...args) => {
    if (timerId !== null) clearTimeout(timerId);
    timerId = setTimeout(() => {
      timerId = null;
      fn(...args);
    }, delayMs);
  };
}
```

## `Map`, `Set` (ES2025 Set Methods) & Iterators
Use `Map` for frequent key lookups/insertions with non-string keys, and `Set` for O(1) membership checks and set algebra (`union`, `intersection`, `difference`).

```js
const allowed = new Set(["go", "php", "ts", "py"]);
const requested = new Set(["go", "rust"]);

const supported = allowed.intersection(requested); // Set { 'go' }
const missing = requested.difference(allowed);     // Set { 'rust' }
```
