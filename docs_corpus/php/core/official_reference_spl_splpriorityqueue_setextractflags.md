## SplPriorityQueue::setExtractFlags

Sets the mode of extraction

```php
public intSplPriorityQueue::setExtractFlags intflags
```

flags Defines what is extracted by SplPriorityQueue::current, SplPriorityQueue::top and SplPriorityQueue::extract. SplPriorityQueue::EXTR_DATA (0x00000001): Extract the data SplPriorityQueue::EXTR_PRIORITY (0x00000002): Extract the priority SplPriorityQueue::EXTR_BOTH (0x00000003): Extract an array containing both The default mode is SplPriorityQueue::EXTR_DATA.

Returns the flags of extraction.
