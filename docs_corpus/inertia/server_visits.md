# Inertia.js Server Visits and Partial Reloads

Inertia.js replaces client routing with server-driven visits while preserving SPA page dynamics.

## Router Visit Form Submission

Submitting form data using the Inertia router with progress indicators and error handling.

```typescript
import { router } from '@inertiajs/react';

export function submitPost(data: { title: string; body: string }) {
    router.post('/posts', data, {
        preserveScroll: true,
        onSuccess: () => {
            console.log('Post created successfully');
        },
        onError: (errors) => {
            console.error('Validation errors:', errors);
        },
    });
}
```

## Partial Reloads

Partial reloads request a subset of page properties from the server to optimize payload size.

```typescript
router.reload({ only: ['users', 'unreadCount'] });
```
