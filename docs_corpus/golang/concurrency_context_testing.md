# Go Concurrency, Context Cancellation & Table-Driven Testing

## `context.Context` Deadlines, Cancellation & Shutdown
Pass `ctx context.Context` as the first parameter of every I/O or blocking function. Always `defer cancel()` after creating `WithTimeout` or `WithCancel` to avoid timer leaks.

```go
package service

import (
	"context"
	"net/http"
	"time"
)

func FetchWithTimeout(parent context.Context, url string) (*http.Response, error) {
	ctx, cancel := context.WithTimeout(parent, 5*time.Second)
	defer cancel()

	req, err := http.NewRequestWithContext(ctx, http.MethodGet, url, nil)
	if err != nil {
		return nil, err
	}
	return http.DefaultClient.Do(req)
}
```

## Bounded Worker Pools & `select` Multiplexing
Use bounded worker pools (`sync.WaitGroup` + buffered channels) and `select` on `ctx.Done()` to prevent unbounded goroutine growth and memory exhaustion.

```go
package worker

import (
	"context"
	"sync"
)

func RunPool[T any, R any](
	ctx context.Context,
	numWorkers int,
	jobs []T,
	process func(context.Context, T) R,
) []R {
	jobCh := make(chan T)
	resCh := make(chan R, len(jobs))
	var wg sync.WaitGroup

	for range numWorkers {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for job := range jobCh {
				select {
				case <-ctx.Done():
					return
				case resCh <- process(ctx, job):
				}
			}
		}()
	}

	go func() {
		defer close(jobCh)
		for _, job := range jobs {
			select {
			case <-ctx.Done():
				return
			case jobCh <- job:
			}
		}
	}()

	wg.Wait()
	close(resCh)

	results := make([]R, 0, len(jobs))
	for r := range resCh {
		results = append(results, r)
	}
	return results
}
```

## Table-Driven Unit Tests & Subtests (`t.Run`)
Structure Go tests as slice/map test tables executed via `t.Run`, using `t.Helper()` inside custom assertion helpers.

```go
package mathutil

import "testing"

func Add(a, b int) int { return a + b }

func TestAdd(t *testing.T) {
	cases := []struct {
		name string
		a, b int
		want int
	}{
		{name: "positives", a: 2, b: 3, want: 5},
		{name: "zero", a: 0, b: 7, want: 7},
		{name: "negatives", a: -4, b: -6, want: -10},
	}

	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			if got := Add(tc.a, tc.b); got != tc.want {
				t.Fatalf("Add(%d, %d) = %d, want %d", tc.a, tc.b, got, tc.want)
			}
		})
	}
}
```
