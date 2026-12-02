## WeakMap::offsetExists

Checks whether a certain object is in the map

```php
public boolWeakMap::offsetExists objectobject
```

Checks whether the passed object is referenced in the map.

- **object**: Object to check for.

Returns `true` if the object is contained in the map, `false` otherwise.

Like isset, this method returns `false` if the value associated with object is `null`, even though the object is still contained in the map.
