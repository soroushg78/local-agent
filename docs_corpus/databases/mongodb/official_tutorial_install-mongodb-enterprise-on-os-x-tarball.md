.. _install-enterprise-macos-tarball:

# Install MongoDB Enterprise on macOS (.tgz)

.. |arrow| unicode:: U+27A4
.. |edition| replace:: Enterprise
.. |distro-name| replace:: macOS
.. |package-manager| replace:: ``brew``
.. |executable-name| replace:: ``mongod``
.. |mdb-download-link| replace:: `MongoDB Download Center <https://www.mongodb.com/try/download/enterprise/>`__

> **Note:** 

   MongoDB {+current-minor-release+} is the latest minor
   release. Starting with MongoDB 8.2, minor releases are
   available for on-premises deployments (Community and EA) for
   specific use cases. For more information, see
   `release-version-numbers`.

   .. include:: /includes/fact-minor-release-install.rst

## Overview

Use this tutorial to manually install MongoDB {+version+} |edition|
Edition on macOS using a downloaded ``.tgz`` tarball.

:products:`MongoDB Enterprise Edition</mongodb-enterprise-advanced>`
is available on select platforms and contains support for features
related to security and monitoring.

### MongoDB Version

This tutorial installs MongoDB {+version+} |edition| Edition. To install
a different version of MongoDB |edition|, use the version drop-down menu
in the sidebar and select the documentation for that version.

## Considerations

### MongoDB Shell, ``mongosh``

When you use the ``.tgz`` package to install the server, you need to
follow the :mongosh:`mongosh installation instructions </install>` to
download and install :mongosh:`mongosh </>` separately.

### Platform Support

MongoDB {+version+} Enterprise Edition supports macOS 15 or later, and
requires a Haswell or newer CPU architecture.

For more information, see `prod-notes-supported-platforms`.

### Production Notes

Before deploying MongoDB in a production environment, see the
`/administration/production-notes` document for
performance considerations and configuration recommendations.

## Install MongoDB Enterprise Edition

To manually install MongoDB |edition| Edition from the ``.tgz``,
complete the following steps:

## Run MongoDB Enterprise Edition

ulimit Considerations
   .. include:: /includes/fact-installation-ulimit.rst

### Procedure

Follow these steps to run MongoDB |edition| Edition. These instructions
assume that you are using the default settings.

## Additional Information

### Localhost Binding by Default

By default, MongoDB launches with :setting:`~net.bindIp` set to
``127.0.0.1``, which binds it to the localhost network interface. This
means that the |executable-name| instance only accepts connections from
clients running on the same machine. To allow remote clients to access
the |executable-name| instance or to initialize a :term:`replica set` on
the instance, you must bind |executable-name| to a publicly-accessible
network interface.

To bind the network interface, use the :setting:`~net.bindIp` setting in
the configuration file or start |executable-name| with the
:option:`--bind_ip <mongod --bind_ip>` command-line option.

> **Note:** 

   Before you bind your instance to a publicly-accessible IP address,
   you must secure your cluster from unauthorized access. For a complete
   list of security recommendations, see
   `security-checklist`. At minimum, consider
   `enabling authentication` and :ref:`hardening
   network infrastructure <network-config-hardening>`.

For more information on configuring :setting:`~net.bindIp`, see
`ip-binding`.
