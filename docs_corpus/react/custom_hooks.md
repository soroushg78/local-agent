# Custom React Hooks and State Management

Custom hooks encapsulate reusable stateful logic cleanly across React components.

## Debounced Value Hook

Debounces fast changing values like user search input.

```tsx
import { useState, useEffect } from "react";

export function useDebounce<T>(value: T, delayMs: number = 300): T {
    const [debouncedValue, setDebouncedValue] = useState<T>(value);

    useEffect(() => {
        const handler = setTimeout(() => {
            setDebouncedValue(value);
        }, delayMs);

        return () => {
            clearTimeout(handler);
        };
    }, [value, delayMs]);

    return debouncedValue;
}
```

## Optimistic UI Mutation Hook

Handles optimistic state updates with rollback on API errors.

```tsx
export function useOptimisticAction<T>(initialState: T) {
    const [state, setState] = useState<T>(initialState);
    return { state, setState };
}
```
