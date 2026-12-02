# Apache HTTP Server: event

The event Multi-Processing Module (MPM) is,
    as its name implies, an asynchronous, event-based implementation
    designed to allow more requests to be served simultaneously by
    passing off some processing work to the listeners threads, freeing up
    the worker threads to serve new requests.

    To use the event MPM, add
      `--with-mpm=event` to the `configure`
      script's arguments when building the `httpd`.

    When built as a DSO module, it can be loaded with:

    
```apacheconf
LoadModule mpm_event_module modules/mod_mpm_event.so
```

## Relationship with the Worker MPM

event is based on the worker MPM, which implements a hybrid
multi-process multi-threaded server. A single control process (the parent) is responsible for launching
child processes. Each child process creates a fixed number of server
threads as specified in the `ThreadsPerChild` directive, as well
as a listener thread which listens for connections and passes them to a worker thread for processing when they arrive.

Run-time configuration directives are identical to those provided by worker, with the only addition
of the `AsyncRequestWorkerFactor`.

## How it Works

The original goal of this MPM was to fix the 'keep alive problem' in HTTP. After a client
    completes the first request, it can keep the connection
    open, sending further requests using the same socket and saving
    significant overhead in creating TCP connections. However,
    Apache HTTP Server traditionally keeps an entire child
    process/thread waiting for data from the client, which brings its own disadvantages.
    To solve this problem, this MPM uses a dedicated listener thread for each process
    along with a pool of worker threads, sharing queues specific for those
    requests in keep-alive mode (or, more simply, "readable"), those in write-
    completion mode, and those in the process of shutting down ("closing").
    An event loop, triggered on the status of the socket's availability,
    adjusts these queues and pushes work to the worker pool.

This new architecture, leveraging non-blocking sockets and modern kernel
       features exposed by APR (like Linux's epoll),
       no longer requires the `mpm-accept` `Mutex`
       configured to avoid the thundering herd problem.

The total amount of connections that a single process/threads block can handle is regulated
        by the `AsyncRequestWorkerFactor` directive.

## Requirements

This MPM depends on APR's atomic
    compare-and-swap operations for thread synchronization. If you are
    compiling for an x86 target and you don't need to support 386s, or
    you are compiling for a SPARC and you don't need to run on
    pre-UltraSPARC chips, add
    `--enable-nonportable-atomics=yes` to the
    `configure` script's arguments. This will cause
    APR to implement atomic operations using efficient opcodes not
    available in older CPUs.

This MPM does not perform well on older platforms which lack good
    threading, but the requirement for EPoll or KQueue makes this
    moot.

- To use this MPM on FreeBSD, FreeBSD 5.3 or higher is recommended.
      However, it is possible to run this MPM on FreeBSD 5.2.1 if you
      use `libkse` (see `man libmap.conf`).
- For NetBSD, at least version 2.0 is recommended.
- For Linux, a 2.6 kernel is recommended. It is also necessary to
      ensure that your version of `glibc` has been compiled
      with support for EPoll.

## Directive: `CoreDumpDirectory`

## Directive: `EnableExceptionHook`

## Directive: `Group`

## Directive: `Listen`

## Directive: `ListenBacklog`

## Directive: `SendBufferSize`

## Directive: `MaxRequestWorkers`

## Directive: `MaxMemFree`

## Directive: `MaxConnectionsPerChild`

## Directive: `MaxSpareThreads`

## Directive: `MinSpareThreads`

## Directive: `PidFile`

## Directive: `ScoreBoardFile`

## Directive: `ServerLimit`

## Directive: `StartServers`

## Directive: `ThreadLimit`

## Directive: `ThreadsPerChild`

## Directive: `ThreadStackSize`

## Directive: `User`

## Directive: `AsyncRequestWorkerFactor`

**Description:** Limit concurrent connections per process

**Syntax:** `AsyncRequestWorkerFactor `factor``

**Default:** `2`

The event MPM handles some connections in an asynchronous way, where
    request worker threads are only allocated for short periods of time as
    needed, and other connections with one request worker thread reserved per
    connection. This can lead to situations where all workers are tied up and
    no worker thread is available to handle new work on established async
    connections.

To mitigate this problem, the event MPM does two things:

It limits the number of connections accepted per process, depending on the
            number of idle request workers;
        If all workers are busy, it will
            close connections in keep-alive state even if the keep-alive timeout has
            not expired. This allows the respective clients to reconnect to a
            different process which may still have worker threads available.

This directive can be used to fine-tune the per-process connection
    limit. A **process** will only accept new connections if the current number of
    connections (not counting connections in the "closing" state) is lower
    than:

**`ThreadsPerChild` +
        (`AsyncRequestWorkerFactor` *
        `number of idle workers`)**

An estimation of the maximum concurrent connections across all the processes given
        an average value of idle worker threads can be calculated with:

**(`ThreadsPerChild` +
        (`AsyncRequestWorkerFactor` *
        `number of idle workers`)) *
        `ServerLimit`**

Example
    
```apacheconf
ThreadsPerChild = 10
ServerLimit = 4
AsyncRequestWorkerFactor = 2
MaxRequestWorkers = 40

idle_workers = 4 (average for all the processes to keep it simple)

max_connections = (ThreadsPerChild + (AsyncRequestWorkerFactor * idle_workers)) * ServerLimit
                = (10 + (2 * 4)) * 4 = 72
```

When all the worker threads are idle, then absolute maximum numbers of concurrent
        connections can be calculated in a simpler way:

**(`AsyncRequestWorkerFactor` + 1) *
        `MaxRequestWorkers`**

Example
    
```apacheconf
ThreadsPerChild = 10
ServerLimit = 4
MaxRequestWorkers = 40
AsyncRequestWorkerFactor = 2
```

    If all the processes have all threads idle then: 

    
```apacheconf
idle_workers = 10
```

    We can calculate the absolute maximum numbers of concurrent connections in two ways:

    
```apacheconf
max_connections = (ThreadsPerChild + (AsyncRequestWorkerFactor * idle_workers)) * ServerLimit
                = (10 + (2 * 10)) * 4 = 120

max_connections = (AsyncRequestWorkerFactor + 1) * MaxRequestWorkers
                = (2 + 1) * 40 = 120
```

Tuning `AsyncRequestWorkerFactor` requires knowledge about the traffic handled by httpd in each specific use case, so changing the default value requires extensive testing and data gathering from mod_status.

`MaxRequestWorkers` was called
    `MaxClients` prior to version 2.3.13. The above value
    shows that the old name did not accurately describe its meaning for the event MPM.

`AsyncRequestWorkerFactor` can take non-integer
    arguments, e.g "1.5".
