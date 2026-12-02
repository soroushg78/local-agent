## SensitiveParameterValue::__debugInfo

Protects the sensitive value against accidental exposure

```php
public arraySensitiveParameterValue::__debugInfo
```

Returns an empty `array` to protect the sensitive value against accidental exposure when using var_dump.

An empty `array`.

Passing a SensitiveParameterValue object to var_dump <?php $s = new \SensitiveParameterValue('secret'); var_dump($s); ?> object(SensitiveParameterValue)#1 (0) { }
