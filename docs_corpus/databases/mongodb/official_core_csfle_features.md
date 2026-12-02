.. _csfle-features:

# {+csfle-abbrev+} Features

## Overview

On this page, you can learn about the security benefits of {+csfle+}
({+csfle-abbrev+}), and how {+csfle-abbrev+} compares to other
security mechanisms supported by MongoDB. You can also view a
fictional scenario that demonstrates the value of
{+csfle-abbrev+} in securing your data.

.. _csfle-features-csfle:

## {+csfle+}

{+csfle+} ({+csfle-abbrev+}) is a feature of MongoDB
that enables a client application to encrypt data before transporting
it over the network. Sensitive data is transparently encrypted and decrypted
by the client and only communicated to and from the server in encrypted
form. {+csfle-abbrev+} keeps encrypted fields secure in the following
scenarios:

- Direct access to encrypted fields by a database superuser
- Access to encrypted fields by reading the server's memory
- Capture of encrypted fields over an insecure network
- Access to on-disk encrypted fields by reading database or backup files

While all clients have access to the non-sensitive data fields,
only appropriately-configured {+csfle-abbrev+} clients are able to
read and write the encrypted data fields.

> **Note:** Remote {+kms-long+}

   When you use {+csfle-abbrev+} in production, you must use a remote
   {+kms-long+} (KMS) to store your encryption key.

   To view a step-by-step guide demonstrating how to use a remote KMS with
   {+csfle-abbrev+}, see :ref:`<csfle-tutorial-automatic-encryption>`.

   To view a list of all supported KMS providers, see
   :ref:`<qe-fundamentals-kms-providers>`.

   To learn more about why you should use a remote KMS, see
   `qe-reasons-to-use-remote-kms`.

.. _csfle-feature-comparison:

## Other Security Mechanisms

This section describes the following security mechanisms supported by
MongoDB and explains their use cases and limitations:

- :ref:`<csfle-features-role-based-access-control>`
- :ref:`<csfle-features-encryption-at-rest>`
- :ref:`<csfle-features-transport-encryption>`

.. _csfle-features-role-based-access-control:

### Role-Based Access Control

Role-Based Access Control is a security mechanism that
allows administrators to grant and restrict collection-level permissions
for users. With the appropriate role definition and assignment, this
solution prevents accidental disclosure of data and access.

Role-Based Access control cannot protect against the following scenarios:

- Capture of the data over an insecure network
- Access to on-disk data by reading database or backup files
- Access to data by reading the server's memory
- Direct access to data by a database superuser

To learn more, see
:manual:`Role-Based Access Control </core/authorization/>`.

.. _csfle-features-encryption-at-rest:

### Encryption at Rest

Encryption at Rest is a mechanism that encrypts database files on disk.
This mechanism prevents a person who lacks database credentials, but has
access to the computer hosting your database, from viewing your data.

This mechanism does not protect your data against the following scenarios:

- Capture of the data over an insecure network
- Access to data by reading the server's memory
- Direct access to data by a database superuser

To learn more, see
:manual:`Encryption at Rest </core/security-encryption-at-rest/>`.

.. _csfle-features-transport-encryption:

### Transport Encryption (TLS/SSL)

Transport Encryption using TLS/SSL encrypts your data over the network.
TLS/SSL protects your data as it travels over an insecure network, but
cannot protect your data from a privileged user or as it sits on disk.

To learn more, see
:manual:`Transport Encryption using TLS/SSL </core/security-transport-encryption/>`

## Comparison of Features

To learn more about {+qe+}, see `{+qe+} Features`.

The following table describes potential security threats and how
MongoDB encryption features address them. Use these mechanisms together:
Role-Based Access Control, Encryption at Rest, Transport Encryption, and
In-Use Encryption. Note that you can't use both {+csfle+} and {+qe+} in the 
same collection.

> **Note:** 

   This is a high-level summary meant for general comparison. For detailed
   information, see the
   `Overview of {+qe+}
   <https://cdn.bfldr.com/2URK6TO/as/64kp46t53v34xw37gkngbrg/An_Overview_of_Queryable_Encryption>`__
   and
   `Design and Analysis of a Stateless
   Document Database Encryption Scheme
   <https://cdn.bfldr.com/2URK6TO/as/jkwp857q2zr8fj5vqs24f5/Design__Analysis_Stateless_Document_Database_Encryption_Scheme>`__ 
   whitepapers.

.. [#db-exfil]
   
   This assumes exfiltration occurs between completed operations. 
   See `whitepaper <https://cdn.bfldr.com/2URK6TO/as/64kp46t53v34xw37gkngbrg/An_Overview_of_Queryable_Encryption>`__
   for details.

## Scenario

The following fictional scenario demonstrates the value of {+csfle+}
({+csfle-abbrev+}) in securing your application's data, and how
{+csfle-abbrev+} interacts with the other security mechanism discussed
in this guide.

In this scenario, we secure sensitive data on a medical care management
system that stores patients' personal information, insurance
information, and medical records for a fictional company, *MedcoMD*.
None of the patient data is public, and specific data such as their
social security number (SSN, a US government-issued ID number), insurance
policy number, and vital sign measurements are particularly sensitive and
subject to privacy compliance. It is important for the company and the patient
that the data is kept private and secure.

MedcoMD needs this system to satisfy the following use cases:

- Doctors use the system to access patients' medical records, insurance
  information, and add new vital sign measurements.

- Receptionists use the system to verify patients' identities
  using their contact information.

- Receptionists can view a patient's insurance policy provider, but not
  their policy number.

- Receptionists cannot access a patient's medical records.

MedcoMD is also concerned with the disclosure of sensitive data through any
of the following methods:

- Accidental disclosure of data on a receptionist's publicly-viewable
  screen.

- Direct access to the database by a superuser such as a database
  administrator.

- Capture of data over an insecure network.

- Access to data by reading the database server's memory.

- Access to data by reading database or backup files.

What can MedcoMD do to balance the functionality and access restrictions
of their medical care management system?

### Solution

MedcoMD uses the following security mechanisms to satisfy their use cases
and protect against the disclosure of sensitive medical data:

- `Transport Encryption (TLS/SSL)`
  to secure data as it travels over the network.
- `Encryption at Rest`
  to protect against disclosure of data by reading database
  or backup files.
- `Role-Based Access Control`
  to limit the access of database users to the collections necessary for them
  to perform their tasks.
- Encrypting sensitive fields with {+csfle-abbrev+} to satisfy the following
  use cases and constraints:

  * Prevent reading data from server memory as the
    {+csfle-abbrev+} encrypted data is never on the database server in
    an unencrypted form.
  * Allow receptionists to verify patients' identities and
    prevent accidental disclosure of sensitive data on a receptionist's
    publicly viewable screen by providing receptionists with a client
    that is not {+csfle-abbrev+}-enabled.
  * Allow doctors to view sensitive data privately in their offices
    by providing doctors with a {+csfle-abbrev+}-enabled client.

## Learn More

To view a list of security measures you should implement to protect
your MongoDB deployment, see the
:manual:`Security Checklist </administration/security-checklist/>`.

To start using CSFLE, see the :ref:`<csfle-quick-start>`.
