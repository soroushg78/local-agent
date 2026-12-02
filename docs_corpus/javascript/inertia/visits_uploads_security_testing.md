# Inertia.js v2 Visits, Partial Reloads, File Uploads & Testing

## Programmatic Visits (`router.visit`, `get`, `post`, `put`, `delete`)
Navigate or mutate state programmatically via `router` from `@inertiajs/react`, configuring `preserveState`, `preserveScroll`, and lifecycle callbacks (`onBefore`, `onStart`, `onFinish`, `onError`).

```tsx
import { router } from "@inertiajs/react";

export function toggleArchiveProject(projectId: number) {
  router.patch(
    `/projects/${projectId}/archive`,
    { archived: true },
    {
      preserveScroll: true,
      preserveState: true,
      only: ["projects", "flash"],
      onError: (errors) => console.error("Archive failed:", errors),
    }
  );
}
```

## File Uploads (`forceFormData` & Method Spoofing)
Inertia automatically converts payloads containing `File` or `Blob` instances to `FormData`. When updating existing records with files in Laravel/PHP, send a `POST` request with `_method: "put"` because PHP does not parse `multipart/form-data` on native `PUT`/`PATCH` requests.

```tsx
import { useForm } from "@inertiajs/react";

export function AvatarUploadForm({ userId }: { userId: number }) {
  const { data, setData, post, progress, errors } = useForm<{
    _method: string;
    avatar: File | null;
  }>({
    _method: "put",
    avatar: null,
  });

  return (
    <form onSubmit={(e) => { e.preventDefault(); post(`/users/${userId}`); }}>
      <input type="file" onChange={(e) => setData("avatar", e.target.files?.[0] ?? null)} />
      {progress && <progress value={progress.percentage} max="100" />}
      {errors.avatar && <span>{errors.avatar}</span>}
      <button type="submit">Upload</button>
    </form>
  );
}
```

## History Encryption & Error Pages
Enable `Inertia::encryptHistory()` on sensitive routes so browser Back navigation after logout cannot expose cached props, and render custom HTTP status pages (`403`, `404`, `500`, `503`) cleanly via Laravel's exception responder.

## Testing Inertia Responses in Laravel (PHPUnit / Pest)
Use `$response->assertInertia(fn (Assert $page) => ...)` to verify page component names, exact prop structures, and deferred prop availability.

```php
<?php

use Inertia\Testing\AssertableInertia as Assert;

test('dashboard renders expected projects', function () {
    $this->actingAs($user)
        ->get('/dashboard')
        ->assertOk()
        ->assertInertia(fn (Assert $page) => $page
            ->component('Dashboard/Index')
            ->has('projects', 3)
            ->where('auth.user.email', $user->email)
        );
});
```
