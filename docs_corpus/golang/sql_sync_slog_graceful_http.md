# Go Standard Library: SQL, `sync`, Streaming `io` & Graceful Shutdown

## Safe SQL Queries & Transactions (`database/sql`)
Use parameterized queries (`$1` / `?`) with `QueryContext` and `ExecContext`, always `defer rows.Close()` and check `rows.Err()` after iteration. Wrap multi-statement writes in `BeginTx` with deferred `Rollback()`.

```go
package repo

import (
	"context"
	"database/sql"
	"errors"
)

func Transfer(ctx context.Context, db *sql.DB, fromID, toID string, amount int64) (err error) {
	tx, err := db.BeginTx(ctx, nil)
	if err != nil {
		return err
	}
	defer func() {
		if err != nil {
			_ = tx.Rollback()
		}
	}()

	res, err := tx.ExecContext(ctx, "UPDATE accounts SET balance = balance - $1 WHERE id = $2 AND balance >= $1", amount, fromID)
	if err != nil {
		return err
	}
	affected, err := res.RowsAffected()
	if err != nil {
		return err
	}
	if affected != 1 {
		return errors.New("insufficient balance")
	}

	if _, err = tx.ExecContext(ctx, "UPDATE accounts SET balance = balance + $1 WHERE id = $2", amount, toID); err != nil {
		return err
	}
	return tx.Commit()
}
```

## `sync.RWMutex`, `sync.Once` & Atomic Counters
Protect shared in-memory caches with `sync.RWMutex` (`RLock` for readers, `Lock` for writers), use `sync.OnceValue` (Go 1.21+) for lazy thread-safe singletons, and prefer `atomic.Int64` for counters.

```go
package cache

import "sync"

type SafeRegistry[V any] struct {
	mu    sync.RWMutex
	items map[string]V
}

func (r *SafeRegistry[V]) Get(key string) (V, bool) {
	r.mu.RLock()
	defer r.mu.RUnlock()
	v, ok := r.items[key]
	return v, ok
}
```

## Graceful `http.Server` Shutdown & `log/slog`
Listen for `SIGINT`/`SIGTERM` via `signal.NotifyContext`, call `server.Shutdown(shutdownCtx)` to drain in-flight requests cleanly, and log structured attributes using `log/slog`.

```go
package main

import (
	"context"
	"log/slog"
	"net/http"
	"os/signal"
	"syscall"
	"time"
)

func serveGracefully(ctx context.Context, handler http.Handler) error {
	sigCtx, stop := signal.NotifyContext(ctx, syscall.SIGINT, syscall.SIGTERM)
	defer stop()

	srv := &http.Server{Addr: ":8080", Handler: handler, ReadHeaderTimeout: 5 * time.Second}
	go func() {
		<-sigCtx.Done()
		shutdownCtx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
		defer cancel()
		_ = srv.Shutdown(shutdownCtx)
	}()

	slog.Info("server starting", "addr", srv.Addr)
	if err := srv.ListenAndServe(); err != nil && err != http.ErrServerClosed {
		return err
	}
	return nil
}
```
