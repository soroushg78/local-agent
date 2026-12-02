# Fetch API

The Fetch API provides an interface for fetching resources (including across the network). It is a more powerful and flexible replacement for .

## Concepts and usage

The Fetch API uses  and  objects (and other things involved with network requests), as well as related concepts such as CORS and the HTTP Origin header semantics.

For making a request and fetching a resource, use the `Window/fetch` method. It is a global method in both  and  contexts. This makes it available in pretty much any context you might want to fetch resources in.

The `fetch()` method takes one mandatory argument, the path to the resource you want to fetch. It returns a  that resolves to the  to that request — as soon as the server responds with headers — **even if the server response is an HTTP error status**. You can also optionally pass in an `init` options object as the second argument (see ).

Once a  is retrieved, there are a number of methods available to define what the body content is and how it should be handled.

You can create a request and response directly using the  and  constructors, but it's uncommon to do this directly. Instead, these are more likely to be created as results of other API actions (for example,  from service workers).

Find out more about using the Fetch API features in [Using Fetch](/en-US/docs/Web/API/Fetch_API/Using_Fetch).

### Deferred Fetch

The `Window/fetchLater` API enables a developer to request a _deferred fetch_, that can be sent after a specified period of time, or when the page is closed or navigated away from. See [Using Deferred Fetch](/en-US/docs/Web/API/Fetch_API/Using_Deferred_Fetch).

## Interfaces

- `Window.fetch()` and `WorkerGlobalScope.fetch()`
  - : The `fetch()` method used to fetch a resource.
- `Window.fetchLater()`
  - : Used to make a deferred fetch request.
- `DeferredRequestInit`
  - : Represents the set of options that can be used to configure a deferred fetch request.
- `FetchLaterResult`
  - : Represents the result of requesting a deferred fetch.
- 
  - : Represents response/request headers, allowing you to query them and take different actions depending on the results.
- 
  - : Represents a resource request.
- 
  - : Represents the response to a request.

## HTTP headers

- 
  - : Controls the [top-level quota](/en-US/docs/Web/API/Fetch_API/Using_Deferred_Fetch#quotas) for the `fetchLater()` API.
- 
  - : Controls the [shared cross-origin subframe quota](/en-US/docs/Web/API/Fetch_API/Using_Deferred_Fetch#quotas) for the `fetchLater()` API.

## Specifications

## Browser compatibility

## See also

- [Using Fetch](/en-US/docs/Web/API/Fetch_API/Using_Fetch)
- [Service Worker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
- [Local network access](/en-US/docs/Web/Security/Defenses/Local_network_access)
