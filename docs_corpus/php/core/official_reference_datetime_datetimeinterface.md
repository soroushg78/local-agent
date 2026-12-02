# The DateTimeInterface interface

DateTimeInterface was created so that parameter, return, or property type declarations may accept either DateTimeImmutable or DateTime as a value. It is not possible to implement this interface with userland classes.

Common constants that allow for formatting DateTimeImmutable or DateTime objects through DateTimeImmutable::format and DateTime::format are also defined on this interface.

- **DateTimeInterface::ATOM string**: Atom (example: 2005-08-15T15:52:01+00:00); compatible with ISO-8601, RFC 3339, and XML Schema

- **DateTimeInterface::COOKIE string**: HTTP Cookies (example: Monday, 15-Aug-2005 15:52:01 UTC)

- **DateTimeInterface::ISO8601 string**: ISO-8601-like (example: 2005-08-15T15:52:01+0000)

This format is not compatible with ISO-8601, but is left this way for backward compatibility reasons. Use DateTimeInterface::ISO8601_EXPANDED, DateTimeInterface::ATOM for compatibility with ISO-8601 instead. (ref ISO8601:2004 section 4.3.3 clause d)

- **DateTimeInterface::ISO8601_EXPANDED string**: ISO-8601 Expanded (example: +10191-07-26T08:59:52+01:00)

This format allows for year ranges outside of ISO-8601's normal range of 0000-9999 by always including a sign character. It also ensures that the timezone part (+01:00) is compatible with ISO-8601.

- **DateTimeInterface::RFC822 string**: RFC 822 (example: Mon, 15 Aug 05 15:52:01 +0000)

- **DateTimeInterface::RFC850 string**: RFC 850 (example: Monday, 15-Aug-05 15:52:01 UTC)

- **DateTimeInterface::RFC1036 string**: RFC 1036 (example: Mon, 15 Aug 05 15:52:01 +0000)

- **DateTimeInterface::RFC1123 string**: RFC 1123 (example: Mon, 15 Aug 2005 15:52:01 +0000)

- **DateTimeInterface::RFC7231 string**: RFC 7231 (since PHP 7.0.19 and 7.1.5) (example: Sat, 30 Apr 2016 17:52:13 GMT)

- **DateTimeInterface::RFC2822 string**: RFC 2822 (example: Mon, 15 Aug 2005 15:52:01 +0000)

- **DateTimeInterface::RFC3339 string**: Same as DATE_ATOM

- **DateTimeInterface::RFC3339_EXTENDED string**: RFC 3339 EXTENDED format (example: 2005-08-15T15:52:01.000+00:00)

- **DateTimeInterface::RSS string**: RSS (example: Mon, 15 Aug 2005 15:52:01 +0000)

- **DateTimeInterface::W3C string**: World Wide Web Consortium (example: 2005-08-15T15:52:01+00:00)

8.5.0 The DATE_RFC7231 and DateTimeInterface::RFC7231 constants have been deprecated. 8.4.0 The class constants are now typed. 8.2.0 The constant DateTimeInterface::ISO8601_EXPANDED was added. 7.2.0 The class constants of DateTime are now defined on DateTimeInterface.
