## DateTimeZone::listIdentifiers

## timezone_identifiers_list

Returns a numerically indexed array containing all defined timezone identifiers

```php
public static arrayDateTimeZone::listIdentifiers inttimezoneGroupDateTimeZone::ALL stringnullcountryCode`null`
```

```php
arraytimezone_identifiers_list inttimezoneGroupDateTimeZone::ALL stringnullcountryCode`null`
```

Return the list of IANA Time Zone identifiers.

It's possible to detect the client (browser) timezone with JavaScript using Intl.DateTimeFormat or Temporal.ZonedDateTime.

timezoneGroup One of the DateTimeZone class constants (or a combination). countryCode A two-letter (uppercase) ISO 3166-1 compatible country code. This option is only used when timezoneGroup is set to DateTimeZone::PER_COUNTRY.

Returns the array of timezone identifiers. Only non-outdated items are returned. To get all, including outdated timezone identifiers, use the DateTimeZone::ALL_WITH_BC as value for timezoneGroup.

8.0.0 Prior to this version, `false` was returned on failure. 7.1.0 countryCode is nullable now.

List identifiers with location comments <?php $identifiers = DateTimeZone::listIdentifiers(DateTimeZone::ALL); foreach ($identifiers as $tzid) { $tz = new DateTimeZone($tzid); $comments = $tz->getLocation()['comments']; echo $tzid . " (" . ($comments ?: 'Whole region') . ")\n"; } America/Antigua (Whole region) America/Araguaina (Tocantins) America/Argentina/Buenos_Aires (Buenos Aires (BA, CF)) America/Argentina/Catamarca (Catamarca (CT), Chubut (CH)) America/Argentina/Cordoba (Argentina (most areas: CB, CC, CN, ER, FM, MN, SE, SF)) // (Output trimmed due to length)

Listing identifiers for a specific region <?php $timezone_identifiers = DateTimeZone::listIdentifiers( DateTimeZone::ASIA ); for ($i=0; $i < 5; $i++) { echo "$timezone_identifiers[$i]\n"; } Asia/Aden Asia/Almaty Asia/Amman Asia/Anadyr Asia/Aqtau

Listing identifiers for multiple regions <?php $timezone_identifiers = DateTimeZone::listIdentifiers( DateTimeZone::ASIA | DateTimeZone::PACIFIC ); echo implode( ', ', $timezone_identifiers ); Asia/Aden, Asia/Almaty, Asia/Amman, Asia/Anadyr, Asia/Aqtau, Asia/Aqtobe, Asia/Ashgabat, Asia/Atyrau, Asia/Baghdad, Asia/Bahrain, Asia/Baku, Asia/Bangkok, Asia/Barnaul, Asia/Beirut, Asia/Bishkek, Asia/Brunei, Asia/Chita, Asia/Choibalsan, Asia/Colombo, Asia/Damascus, Asia/Dhaka, Asia/Dili, Asia/Dubai, Asia/Dushanbe, Asia/Famagusta, Asia/Gaza, Asia/Hebron, Asia/Ho_Chi_Minh, Asia/Hong_Kong, Asia/Hovd, Asia/Irkutsk, Asia/Jakarta, Asia/Jayapura, Asia/Jerusalem, Asia/Kabul, Asia/Kamchatka, Asia/Karachi, Asia/Kathmandu, Asia/Khandyga, Asia/Kolkata, Asia/Krasnoyarsk, Asia/Kuala_Lumpur, Asia/Kuching, Asia/Kuwait, Asia/Macau, Asia/Magadan, Asia/Makassar, Asia/Manila, Asia/Muscat, Asia/Nicosia, Asia/Novokuznetsk, Asia/Novosibirsk, Asia/Omsk, Asia/Oral, Asia/Phnom_Penh, Asia/Pontianak, Asia/Pyongyang, Asia/Qatar, Asia/Qostanay, Asia/Qyzylorda, Asia/Riyadh, Asia/Sakhalin, Asia/Samarkand, Asia/Seoul, Asia/Shanghai, Asia/Singapore, Asia/Srednekolymsk, Asia/Taipei, Asia/Tashkent, Asia/Tbilisi, Asia/Tehran, Asia/Thimphu, Asia/Tokyo, Asia/Tomsk, Asia/Ulaanbaatar, Asia/Urumqi, Asia/Ust-Nera, Asia/Vientiane, Asia/Vladivostok, Asia/Yakutsk, Asia/Yangon, Asia/Yekaterinburg, Asia/Yerevan, Pacific/Apia, Pacific/Auckland, Pacific/Bougainville, Pacific/Chatham, Pacific/Chuuk, Pacific/Easter, Pacific/Efate, Pacific/Fakaofo, Pacific/Fiji, Pacific/Funafuti, Pacific/Galapagos, Pacific/Gambier, Pacific/Guadalcanal, Pacific/Guam, Pacific/Honolulu, Pacific/Kanton, Pacific/Kiritimati, Pacific/Kosrae, Pacific/Kwajalein, Pacific/Majuro, Pacific/Marquesas, Pacific/Midway, Pacific/Nauru, Pacific/Niue, Pacific/Norfolk, Pacific/Noumea, Pacific/Pago_Pago, Pacific/Palau, Pacific/Pitcairn, Pacific/Pohnpei, Pacific/Port_Moresby, Pacific/Rarotonga, Pacific/Saipan, Pacific/Tahiti, Pacific/Tarawa, Pacific/Tongatapu, Pacific/Wake, Pacific/Wallis

Listing identifiers for a single country <?php $timezone_identifiers = DateTimeZone::listIdentifiers( DateTimeZone::PER_COUNTRY, "UA" ); foreach( $timezone_identifiers as $identifier ) { echo "$identifier\n"; } Europe/Kyiv Europe/Simferopol Europe/Uzhgorod Europe/Zaporozhye

timezone_abbreviations_list
