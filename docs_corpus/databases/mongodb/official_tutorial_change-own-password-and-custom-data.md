.. _change-password-custom-data:

# Change Your Password and Custom Data

## Overview

Users with appropriate privileges can change their own passwords and
custom data. :data:`Custom data <admin.system.users.customData>` stores
optional user information.

## Considerations

To generate a strong password for use in this procedure, you can use the
``openssl`` utility's ``rand`` command. For example, issue ``openssl
rand`` with the following options to create a base64-encoded string of 48
pseudo-random bytes:

```bash
openssl rand -base64 48
```

.. _change-own-password-prereq:

## Prerequisites

To modify your own password and custom data, you must have privileges
that grant :authaction:`changeOwnPassword` and
:authaction:`changeOwnCustomData` :ref:`actions
<security-user-actions>` respectively on the user's database.

## Procedure
