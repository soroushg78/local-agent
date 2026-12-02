# Inertia.js v2 Complete React & Laravel Reference

## Forms with `useForm` & Validation Error Handling
Use `useForm` from `@inertiajs/react` to manage form fields, submission loading states (`processing`), server validation errors (`errors`), dirty tracking (`isDirty`), file uploads, and form resets.

```tsx
import { useForm } from "@inertiajs/react";

export function CreateOrderForm() {
  const { data, setData, post, processing, errors, reset, recentlySuccessful } = useForm({
    customer_id: "",
    amount_cents: 1000,
    notes: "",
  });

  function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    post("/orders", {
      preserveScroll: true,
      onSuccess: () => reset("notes"),
    });
  }

  return (
    <form onSubmit={handleSubmit}>
      <input
        value={data.customer_id}
        onChange={(e) => setData("customer_id", e.target.value)}
      />
      {errors.customer_id && <div className="error">{errors.customer_id}</div>}
      <button type="submit" disabled={processing}>
        {processing ? "Submitting..." : "Create Order"}
      </button>
      {recentlySuccessful && <span>Saved!</span>}
    </form>
  );
}
```

## Inertia v2 Deferred Props & `<WhenVisible>` Lazy Loading
Defer non-critical heavy queries on the Laravel server using `Inertia::defer()`, and render progressive skeletons in React until data resolves or enters the viewport with `<WhenVisible>`.

```php
<?php

use Inertia\Inertia;
use Inertia\Response;

class DashboardController extends Controller
{
    public function index(): Response
    {
        return Inertia::render('Dashboard', [
            'summary' => fn () => $this->fastSummary(),
            'revenueChart' => Inertia::defer(fn () => $this->heavyRevenueQuery()),
            'auditLogs' => Inertia::defer(fn () => $this->recentAuditLogs(), 'logs'),
        ]);
    }
}
```

```tsx
import { Deferred, WhenVisible } from "@inertiajs/react";

export function Dashboard({ summary }: { summary: unknown }) {
  return (
    <div>
      <Deferred data="revenueChart" fallback={<div>Loading chart...</div>}>
        <RevenueChart />
      </Deferred>

      <WhenVisible data="auditLogs" buffer={300} fallback={<div>Scroll to load logs...</div>}>
        <AuditLogTable />
      </WhenVisible>
    </div>
  );
}
```

## Inertia v2 Polling (`usePoll`), Prefetching & Partial Reloads
Use `router.reload({ only: ['stats'] })` for partial reloads, `<Link prefetch>` or `router.prefetch()` for instant navigation, and `usePoll` for live server polling with automatic tab-visibility throttling.

```tsx
import { Link, router, usePoll } from "@inertiajs/react";

export function LiveJobMonitor({ jobId }: { jobId: string }) {
  const { start, stop } = usePoll(3000, {
    only: ["jobStatus", "logs"],
    onFinish: () => console.log("Polled job", jobId),
  });

  function refreshOnlyStatus() {
    router.reload({ only: ["jobStatus"], preserveScroll: true });
  }

  return (
    <div>
      <Link href={`/jobs/${jobId}/details`} prefetch="hover">View Details</Link>
      <button onClick={refreshOnlyStatus}>Refresh</button>
      <button onClick={start}>Resume</button>
      <button onClick={stop}>Pause</button>
    </div>
  );
}
```

## Shared Data (`HandleInertiaRequests`) & Flash Messages
Share authenticated user context, permissions, and flash notifications globally across all pages via Laravel middleware `HandleInertiaRequests::share()`. Access them in any React page with `usePage().props`.

```php
<?php

class HandleInertiaRequests extends Middleware
{
    public function share(Request $request): array
    {
        return [
            ...parent::share($request),
            'auth' => [
                'user' => fn () => $request->user()?->only('id', 'name', 'email'),
            ],
            'flash' => [
                'success' => fn () => $request->session()->get('success'),
                'error' => fn () => $request->session()->get('error'),
            ],
        ];
    }
}
```
