# React 19 Core Hooks, State & Actions

## Functional Components & `useState` / `useReducer`
Keep state minimal and derive values during render rather than synchronizing state with `useEffect`. Use functional updates (`setCount(c => c + 1)`) whenever new state depends on previous state, and `useReducer` for complex multi-field transitions.

```tsx
import { useReducer } from "react";

type FilterAction =
  | { type: "set_query"; query: string }
  | { type: "toggle_active" }
  | { type: "reset" };

interface FilterState {
  query: string;
  onlyActive: boolean;
}

function filterReducer(state: FilterState, action: FilterAction): FilterState {
  switch (action.type) {
    case "set_query":
      return { ...state, query: action.query };
    case "toggle_active":
      return { ...state, onlyActive: !state.onlyActive };
    case "reset":
      return { query: "", onlyActive: false };
  }
}
```

## React 19 `useActionState`, `useOptimistic` & Form Actions
React 19 handles async form submissions natively with `useActionState(actionFn, initialState)`, returning `[state, formAction, isPending]`, and `useOptimistic` for instant UI feedback while requests are in flight.

```tsx
import { useActionState, useOptimistic } from "react";

interface SaveState {
  error: string | null;
  savedTitle: string;
}

export function TitleEditor({ initialTitle, saveOnServer }: {
  initialTitle: string;
  saveOnServer: (title: string) => Promise<void>;
}) {
  const [optimisticTitle, setOptimisticTitle] = useOptimistic(initialTitle);

  const [state, submitAction, isPending] = useActionState<SaveState, FormData>(
    async (_prev, formData) => {
      const next = String(formData.get("title") ?? "").trim();
      if (!next) return { error: "Title cannot be empty", savedTitle: _prev.savedTitle };
      setOptimisticTitle(next);
      await saveOnServer(next);
      return { error: null, savedTitle: next };
    },
    { error: null, savedTitle: initialTitle }
  );

  return (
    <form action={submitAction}>
      <p>Current: {optimisticTitle}</p>
      <input name="title" defaultValue={state.savedTitle} />
      <button disabled={isPending}>{isPending ? "Saving..." : "Save"}</button>
      {state.error && <span role="alert">{state.error}</span>}
    </form>
  );
}
```

## `useEffect` Cleanup & `AbortController`
Use `useEffect` strictly for synchronizing with external systems (subscriptions, timers, WebSockets, DOM APIs). Always return a cleanup function to prevent memory leaks and race conditions.

```tsx
import { useEffect, useState } from "react";

export function useDebouncedSearch<T>(query: string, fetcher: (q: string, signal: AbortSignal) => Promise<T[]>) {
  const [results, setResults] = useState<T[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!query.trim()) {
      setResults([]);
      return;
    }
    const controller = new AbortController();
    const timer = setTimeout(async () => {
      setLoading(true);
      try {
        const data = await fetcher(query, controller.signal);
        setResults(data);
      } catch (err) {
        if ((err as Error).name !== "AbortError") throw err;
      } finally {
        setLoading(false);
      }
    }, 250);

    return () => {
      clearTimeout(timer);
      controller.abort();
    };
  }, [query, fetcher]);

  return { results, loading };
}
```

## React 19 `ref` as a Prop & `use()` API
In React 19, function components accept `ref` directly as a regular prop (no `forwardRef` needed), and `use(Context)` can be called conditionally after early returns.

```tsx
import { createContext, use } from "react";

const ThemeContext = createContext<"light" | "dark">("dark");

export function TextInput({
  inputRef,
  enabled,
}: {
  inputRef?: React.Ref<HTMLInputElement>;
  enabled: boolean;
}) {
  if (!enabled) return null;
  const theme = use(ThemeContext);
  return <input ref={inputRef} data-theme={theme} />;
}
```
