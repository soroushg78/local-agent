# The SensitiveParameterValue class

The SensitiveParameterValue class allows wrapping sensitive values to protect them against accidental exposure.

Values of parameters having the SensitiveParameter attribute will automatically be wrapped inside of a SensitiveParameterValue object within stack traces.

- **value**: The sensitive value to be protected against accidental exposure.
