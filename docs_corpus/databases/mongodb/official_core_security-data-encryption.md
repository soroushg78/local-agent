.. _security-data-encryption:

# Encryption

MongoDB provides the following encryption methods:

- `security-in-use-encryption`
- `security-encryption-at-rest`
- `transport-encryption`

## In-Use Encryption

MongoDB provides two approaches to :term:`In-Use Encryption`:

- `{+qe+}` 
- `{+csfle+}`. 

For more information, see `security-in-use-encryption`. 

## Encryption at Rest

Encryption at rest, when used in conjunction with transport encryption
and security policies that protect relevant accounts, passwords, and
encryption keys, can help ensure compliance with security and privacy
standards, including HIPAA, PCI-DSS, and FERPA.

For more information, see `security-encryption-at-rest`.

## TLS/SSL (Transport Encryption)

MongoDB supports TLS/SSL (Transport Layer Security/Secure Sockets Layer)
to encrypt all of MongoDB's network traffic. TLS/SSL ensures that
MongoDB network traffic is only readable by the intended client.

For more information, see `transport-encryption`. 

.. toctree::
   :titlesonly:

   In-Use Encryption </core/security-in-use-encryption>
   Encryption at Rest </core/security-encryption-at-rest>
   TLS/SSL </core/security-transport-encryption>
