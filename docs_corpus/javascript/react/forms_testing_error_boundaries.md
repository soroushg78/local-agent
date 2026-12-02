# React Error Boundaries, Memoization & Testing (Vitest + Testing Library)

## Error Boundaries (`react-error-boundary` or Class Component)
Wrap dynamic views, widgets, and Suspense trees in an Error Boundary so runtime render errors degrade gracefully instead of crashing the whole application tree.

```tsx
import { Component, type ErrorInfo, type ReactNode } from "react";

interface Props { fallback: ReactNode; children: ReactNode }
interface State { hasError: boolean }

export class ViewErrorBoundary extends Component<Props, State> {
  state: State = { hasError: false };

  static getDerivedStateFromError(): State {
    return { hasError: true };
  }

  componentDidCatch(error: Error, info: ErrorInfo): void {
    console.error("Render error:", error, info.componentStack);
  }

  render(): ReactNode {
    return this.state.hasError ? this.props.fallback : this.props.children;
  }
}
```

## Memoization (`useMemo`, `useCallback`, `React.memo`) Rules
Measure performance before memoizing. Use `useMemo` only for genuinely expensive calculations or referentially stable props passed to `React.memo` children, and `useCallback` for event callbacks passed into memoized lists or hook dependency arrays.

```tsx
import { memo, useCallback, useMemo, useState } from "react";

const Row = memo(function Row({ id, label, onSelect }: {
  id: string;
  label: string;
  onSelect: (id: string) => void;
}) {
  return <button onClick={() => onSelect(id)}>{label}</button>;
});

export function SearchableList({ items }: { items: { id: string; name: string }[] }) {
  const [filter, setFilter] = useState("");
  const [selectedId, setSelectedId] = useState<string | null>(null);

  const visible = useMemo(
    () => items.filter((item) => item.name.toLowerCase().includes(filter.toLowerCase())),
    [items, filter]
  );

  const handleSelect = useCallback((id: string) => setSelectedId(id), []);

  return (
    <div>
      <input value={filter} onChange={(e) => setFilter(e.target.value)} aria-label="Filter items" />
      <p>Selected: {selectedId ?? "none"}</p>
      {visible.map((item) => (
        <Row key={item.id} id={item.id} label={item.name} onSelect={handleSelect} />
      ))}
    </div>
  );
}
```

## Testing Components with Vitest & `@testing-library/react`
Query elements by accessible roles/labels (`getByRole`, `getByLabelText`) and simulate user input with `@testing-library/user-event` rather than testing internal component state.

```tsx
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { expect, test } from "vitest";
import { SearchableList } from "./SearchableList";

test("filters list items and selects an item", async () => {
  const user = userEvent.setup();
  render(<SearchableList items={[{ id: "1", name: "Laravel" }, { id: "2", name: "FastAPI" }]} />);

  await user.type(screen.getByLabelText("Filter items"), "fast");
  expect(screen.queryByRole("button", { name: "Laravel" })).toBeNull();

  await user.click(screen.getByRole("button", { name: "FastAPI" }));
  expect(screen.getByText("Selected: 2")).toBeInTheDocument();
});
```
