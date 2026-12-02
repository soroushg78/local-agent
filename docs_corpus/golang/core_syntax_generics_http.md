# Go Language Fundamentals, Interfaces, Generics & Error Handling

## Idiomatic Error Handling & Wrapping (`errors.Is` / `errors.As`)
Always check errors immediately, wrap them with `%w` to preserve error chains, and inspect sentinel or typed errors using `errors.Is` and `errors.As`.

```go
package storage

import (
	"errors"
	"fmt"
)

var ErrNotFound = errors.New("record not found")

type ValidationError struct {
	Field   string
	Message string
}

func (e *ValidationError) Error() string {
	return fmt.Sprintf("validation failed on %s: %s", e.Field, e.Message)
}

func LoadOrder(id string) error {
	if id == "" {
		return fmt.Errorf("load order: %w", &ValidationError{Field: "id", Message: "required"})
	}
	return fmt.Errorf("load order %s: %w", id, ErrNotFound)
}
```

## Small Interfaces & Implicit Satisfaction
In Go, accept interfaces and return concrete structs. Keep interfaces small (1-3 methods) and define them in the consumer package rather than the producer package.

```go
package billing

import "context"

type ChargeClient interface {
	Charge(ctx context.Context, customerID string, cents int64) (string, error)
}

type CheckoutService struct {
	client ChargeClient
}

func NewCheckoutService(client ChargeClient) *CheckoutService {
	return &CheckoutService{client: client}
}
```

## Type Parameters (Generics) & Standard `slices` / `maps`
Use Go generics cleanly for reusable containers, filters, and type-safe helpers alongside stdlib `slices` and `maps` (Go 1.21+).

```go
package collections

import (
	"maps"
	"slices"
)

func Filter[T any](items []T, keep func(T) bool) []T {
	out := make([]T, 0, len(items))
	for _, item := range items {
		if keep(item) {
			out = append(out, item)
		}
	}
	return out
}

func SortedKeys[K ~string | ~int, V any](m map[K]V) []K {
	keys := slices.Collect(maps.Keys(m))
	slices.Sort(keys)
	return keys
}
```

## Structured JSON & `net/http` (Go 1.22+ Method Routing)
Go 1.22 `http.ServeMux` supports HTTP method matching (`"GET /items/{id}"`) and path parameters (`r.PathValue("id")`) natively without third-party routers.

```go
package api

import (
	"encoding/json"
	"net/http"
)

type OrderDTO struct {
	ID     string `json:"id"`
	Status string `json:"status"`
}

func RegisterRoutes(mux *http.ServeMux) {
	mux.HandleFunc("GET /api/orders/{id}", func(w http.ResponseWriter, r *http.Request) {
		id := r.PathValue("id")
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(OrderDTO{ID: id, Status: "active"})
	})
}
```
