# TypeScript Strict Patterns & Type Narrowing

## Compiler Strictness & Interfaces vs Type Aliases
Always enable `"strict": true` (`strictNullChecks`, `noImplicitAny`, `noUncheckedIndexedAccess`). Use `interface` for extensible object contracts and `type` for unions, intersections, and mapped types.

```ts
export interface ApiResponse<T> {
  status: "ok" | "error";
  data: T;
  requestId: string;
}

export type AsyncResult<T, E = Error> =
  | { ok: true; value: T }
  | { ok: false; error: E };
```

## Discriminated Unions & Exhaustiveness Checking
Tag union members with a literal field (such as `kind` or `type`) and guard `default` branches with `never` so TypeScript catches unhandled states at compile time.

```ts
type StreamEvent =
  | { type: "thinking"; content: string }
  | { type: "code"; path: string; code: string }
  | { type: "done"; tokens: number };

function assertNever(x: never): never {
  throw new Error(`Unhandled variant: ${JSON.stringify(x)}`);
}

export function handleEvent(ev: StreamEvent): string {
  switch (ev.type) {
    case "thinking":
      return ev.content;
    case "code":
      return `${ev.path}: ${ev.code.length} chars`;
    case "done":
      return `Completed (${ev.tokens} tokens)`;
    default:
      return assertNever(ev);
  }
}
```

## Custom Type Predicates & `satisfies`
Use user-defined type guards (`val is Type`) for runtime API validation, and `satisfies` to validate object shapes without widening literal keys.

```ts
export function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

const ROUTES = {
  health: "/health",
  completions: "/v1/chat/completions",
} as const satisfies Record<string, `/${string}`>;
```

## Essential Utility Types & Generics
Combine `Partial<T>`, `Required<T>`, `Pick<T, K>`, `Omit<T, K>`, `Readonly<T>`, `ReturnType<F>`, and `Awaited<T>` instead of duplicating DTO interfaces.

```ts
export interface UserEntity {
  id: string;
  email: string;
  passwordHash: string;
  createdAt: Date;
}

export type PublicUserDto = Omit<UserEntity, "passwordHash">;
export type UserPatchDto = Partial<Pick<UserEntity, "email">>;
```
