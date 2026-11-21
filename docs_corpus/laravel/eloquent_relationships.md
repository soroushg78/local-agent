# Eloquent ORM Relationships in Laravel

Laravel's Eloquent ORM provides expressive relationship methods between database entities.

## One-to-Many Relationship

A one-to-many relationship links a single parent model to multiple child instances.

```php
<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\HasMany;
use Illuminate\Database\Eloquent\Relations\BelongsTo;

class User extends Model
{
    /** Get all posts authored by this user. */
    public function posts(): HasMany
    {
        return $this->hasMany(Post::class, 'user_id', 'id');
    }
}

class Post extends Model
{
    /** Get author user of this post. */
    public function user(): BelongsTo
    {
        return $this->belongsTo(User::class, 'user_id');
    }
}
```

## Eager Loading and N+1 Prevention

Always prevent N+1 query overhead by eager loading relationship chains.

```php
$users = User::with(['posts' => function ($query) {
    $query->where('published_at', '!=', null)->latest();
}])->get();
```
