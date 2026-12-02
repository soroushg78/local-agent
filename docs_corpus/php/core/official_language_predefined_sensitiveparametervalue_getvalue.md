## SensitiveParameterValue::getValue

Returns the sensitive value

```php
public mixedSensitiveParameterValue::getValue
```

Get the sensitive value.

The sensitive value.

SensitiveParameterValue::getValue example <?php $s = new \SensitiveParameterValue('secret'); echo "The protected value is: ", $s->getValue(), "\n"; ?> The protected value is: secret
