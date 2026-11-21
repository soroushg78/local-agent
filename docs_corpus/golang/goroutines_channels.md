# Goroutines and Channels in Go

Concurrency in Go is built around goroutines and channels, implementing CSP (Communicating Sequential Processes).

## Worker Pool Pattern

A worker pool manages a fixed number of goroutines consuming tasks from a shared channel.

```go
package main

import (
	"context"
	"fmt"
	"sync"
)

type Job struct {
	ID   int
	Data string
}

type Result struct {
	JobID  int
	Output string
	Err    error
}

func Worker(ctx context.Context, id int, jobs <-chan Job, results chan<- Result, wg *sync.WaitGroup) {
	defer wg.Done()
	for {
		select {
		case <-ctx.Done():
			return
		case job, ok := <-jobs:
			if !ok {
				return
			}
			results <- Result{JobID: job.ID, Output: fmt.Sprintf("Worker %d processed job %d", id, job.ID)}
		}
	}
}
```

## Channel Buffering and Synchronization

Unbuffered channels synchronize sender and receiver simultaneously. Buffered channels accept elements up to capacity without blocking.

```go
func RunPipeline() {
	jobs := make(chan Job, 100)
	results := make(chan Result, 100)
	var wg sync.WaitGroup
	ctx, cancel := context.WithCancel(context.Background())
	defer cancel()

	for w := 1; w <= 3; w++ {
		wg.Add(1)
		go Worker(ctx, w, jobs, results, &wg)
	}
}
```
