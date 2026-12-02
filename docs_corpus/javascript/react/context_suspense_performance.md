# React Context, Performance & Composition Patterns

## Context + Reducer Scaling Pattern
Split state context and dispatch context so components that only trigger actions do not re-render when state values change.

```tsx
import { createContext, use, useReducer, type Dispatch, type ReactNode } from "react";

interface ToastItem { id: string; text: string }
type ToastAction = { type: "add"; item: ToastItem } | { type: "dismiss"; id: string };

const ToastStateCtx = createContext<ToastItem[] | null>(null);
const ToastDispatchCtx = createContext<Dispatch<ToastAction> | null>(null);

function toastReducer(state: ToastItem[], action: ToastAction): ToastItem[] {
  if (action.type === "add") return [...state, action.item];
  return state.filter((t) => t.id !== action.id);
}

export function ToastProvider({ children }: { children: ReactNode }) {
  const [toasts, dispatch] = useReducer(toastReducer, []);
  return (
    <ToastStateCtx value={toasts}>
      <ToastDispatchCtx value={dispatch}>{children}</ToastDispatchCtx>
    </ToastStateCtx>
  );
}

export function useToastDispatch(): Dispatch<ToastAction> {
  const dispatch = use(ToastDispatchCtx);
  if (!dispatch) throw new Error("Must be used inside ToastProvider");
  return dispatch;
}
```

## Suspense Boundaries & `useTransition`
Wrap async data boundaries or lazy-loaded routes with `<Suspense fallback={...}>` and mark non-urgent state updates (like tab switching or table filtering) with `startTransition` to keep typing responsive.

```tsx
import { Suspense, lazy, useState, useTransition } from "react";

const HeavyChart = lazy(() => import("./HeavyChart"));

export function AnalyticsView() {
  const [tab, setTab] = useState<"summary" | "chart">("summary");
  const [isPending, startTransition] = useTransition();

  return (
    <div>
      <button onClick={() => startTransition(() => setTab("chart"))}>
        {isPending ? "Loading tab..." : "Open Chart"}
      </button>
      <Suspense fallback={<div>Loading visualization...</div>}>
        {tab === "chart" && <HeavyChart />}
      </Suspense>
    </div>
  );
}
```

## Custom Hooks & Key Stability Rules
Always derive React list keys from stable unique database IDs (`item.id`), never array indices when items can reorder, insert, or delete. Extract reusable DOM/network/subscription behavior into `use*` hooks returning typed tuples or objects.

```tsx
import { useEffect, useState } from "react";

export function useWebSocketJson<T>(url: string) {
  const [lastMessage, setLastMessage] = useState<T | null>(null);
  const [connected, setConnected] = useState(false);

  useEffect(() => {
    const ws = new WebSocket(url);
    ws.onopen = () => setConnected(true);
    ws.onclose = () => setConnected(false);
    ws.onmessage = (event) => {
      setLastMessage(JSON.parse(String(event.data)) as T);
    };
    return () => ws.close();
  }, [url]);

  return { lastMessage, connected };
}
```
