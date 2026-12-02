.. _install-mdb-enterprise-redhat-centos:

# Install MongoDB Enterprise Edition on Red Hat or CentOS

.. |arrow| unicode:: U+27A4
.. |edition| replace:: Enterprise
.. |package-name| replace:: ``{+package-name-enterprise+}``
.. |distro-name| replace:: Red Hat
.. |package-manager| replace:: ``yum``
.. |executable-name| replace:: ``mongod``

.. NOTE: Release Banner: The purpose of this file is to provide
   a single source for release banner information, which is used
   in a few dozen places throughout the server docs, and to
   streamline the release process for server docs.

   - For an upcoming major release with no release candidates yet
     available, this file should have an include directive pointed
     at in-dev.rst. Once release candidates become available, point
     the include directive at rc-available.rst instead.

   - For a major release that is production ready but still
     rolling out across Atlas and on-premises products, point the
     include directive at ga-rollout.rst.

   - For an upcoming minor release, this file should include
     directives for both in-dev.rst and minor-release.rst.

   - For a current minor release, this file should have an include
     directive pointed at minor-release.rst.

   - For a current major release, this file should have this
     comment only, so that it is present and ready for the next
     minor release.

   This include should **not** be used on release notes pages.
   The contents of this include changes from release to release,
   while release notes should remain static. Use the in-dev,
   rc-available, ga-rollout, or minor-release includes directly in
   release notes.

## Overview

Use this tutorial to install MongoDB {+version+} |edition| Edition on
Red Hat Enterprise Linux, CentOS Linux, or Oracle Linux [#oracle-linux]_
using the YUM package manager.

:products:`MongoDB Enterprise Edition</mongodb-enterprise-advanced>`
is available on select platforms and contains support for features
related to security and monitoring.

### MongoDB Version

This tutorial installs MongoDB {+version+} |edition| Edition. To install
a different version of MongoDB |edition|, use the version drop-down menu
in the sidebar and select the documentation for that version.

## Considerations

### Platform Support

MongoDB {+version+} Enterprise Edition supports the following
:red:`64-bit` versions of Red Hat Enterprise Linux (RHEL), CentOS Linux,
Oracle Linux [#oracle-linux]_, Rocky Linux, and AlmaLinux [#rocky-almalinux]_ 
on `x86_64` architecture:

- :abbr:`RHEL (Red Hat Enterprise Linux)` / CentOS Stream / Oracle / Rocky / AlmaLinux 10

- :abbr:`RHEL (Red Hat Enterprise Linux)` / CentOS Stream / Oracle / Rocky / AlmaLinux 9 

- :abbr:`RHEL (Red Hat Enterprise Linux)` / CentOS Stream / Oracle / Rocky / AlmaLinux 8

MongoDB only supports the 64-bit versions of these platforms.

MongoDB {+version+} Enterprise Edition on
:abbr:`RHEL (Red Hat Enterprise Linux)` / CentOS / Oracle / Rocky / Alma 
Linux also supports the 
`ARM64` architecture on
select platforms.

See `prod-notes-supported-platforms` for more information.

.. [#oracle-linux]

   MongoDB only supports Oracle Linux running the Red Hat Compatible
   Kernel (RHCK). MongoDB does **not** support the Unbreakable
   Enterprise Kernel (UEK).

.. [#rocky-almalinux]

   MongoDB on-premises products released for RHEL version 8.0+ are 
   compatible with and supported on Rocky Linux version 8.0+ and 
   AlmaLinux version 8.0+, contingent upon those distributions meeting 
   their obligation to deliver full RHEL compatibility.

### Production Notes

Before deploying MongoDB in a production environment, see the
`/administration/production-notes` document for
performance considerations and configuration recommendations.

.. _install-enterprise-redhat-pkg:

## Install MongoDB Enterprise Edition

Follow these steps to install MongoDB |edition| Edition using the YUM
package manager.

> **Note:** 

   .. include:: /includes/install-mongodb-yum-commands.rst

## Run MongoDB Enterprise Edition

### ulimit

Most Unix-like operating systems limit the system resources that a
process may use. These limits may negatively impact MongoDB operation,
and should be adjusted. See `/reference/ulimit` for the recommended
settings for your platform. 

> **Note:** 

    .. include:: /includes/fact-ulimit-minimum.rst

### Directory Paths

### To Use Default Directories

By default, MongoDB runs using the |mongod-user| user account and
uses the following default directories:

- |mongod-datadir| (the data directory)

- ``/var/log/mongodb`` (the log directory)

The package manager creates the default directories during
installation. The owner and group name are |mongod-user|.

### To Use Non-Default Directories

To use a data directory or log directory other than the default
directories:

#. Create the new directory or directories.

#. Edit the configuration file ``/etc/mongod.conf`` and modify the
   following fields accordingly:

   - :setting:`storage.dbPath` to specify a new data directory path, such as ``/some/data/directory``

   - :setting:`systemLog.path` to specify a new log file path, such as ``/some/log/directory/mongod.log``

#. Ensure that the user running MongoDB has access to the directory or
   directories:

   .. code-block:: bash

      sudo chown -R mongod:mongod <directory>

   If you change the user that runs the MongoDB process, you **must**
   give the new user access to these directories.

#. Configure SELinux if enforced. See
   `install-rhel-configure-selinux`.

.. |mongod-user| replace:: ``mongod``
.. |mongod-datadir| replace:: ``/var/lib/mongo``

### Procedure

Follow these steps to run MongoDB |edition| Edition on your system.
These instructions assume that you are using the default settings.

**Init System**

To run and manage your `~bin.mongod` process, use
your operating system's built-in :term:`init system`. Recent versions of
Linux use **systemd**, which uses the ``systemctl`` command,
while older versions of Linux use **System V init**, which uses
the ``service`` command.

If you are unsure which init system your platform uses, run the
following command:

```bash
ps --no-headers -o comm 1
```

Then select the appropriate tab below based on the result:

- ``systemd`` - select the **systemd (systemctl)** tab below.

- ``init`` - select the **System V Init (service)** tab below.

|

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

### MongoDB Enterprise Edition Packages

MongoDB Enterprise Edition is available from its own dedicated
repository, and contains the following officially-supported packages:

  :header-rows: 1
  :widths: 35 65

  * - Package Name
    - Description

  * - ``{+package-name-enterprise+}``
    - A ``metapackage`` that automatically installs the component
      packages listed below.

  * - ``{+package-name-enterprise+}-database``
    - A ``metapackage`` that automatically installs the component
      packages listed below:

      - ``{+package-name-enterprise+}-server``: contains the
        `~bin.mongod` daemon and associated configuration and
        init scripts.
      - ``{+package-name-enterprise+}-mongos``: contains the
        `~bin.mongos` daemon.
      - ``{+package-name-enterprise+}-cryptd``: contains the
        `mongocryptd` binary.

  * - ``{+package-name+}-mongosh``
    - Contains the MongoDB Shell (`~bin.mongosh`).

  * - ``{+package-name+}-shared-openssl*``
    - Contains the MongoDB Shell that uses the OpenSSL version already
      installed on your computer (`~bin.mongosh`).

  * - ``{+package-name-enterprise+}-tools``
    - A ``metapackage`` that automatically installs the component
      packages listed below:

      - ``mongodb-database-tools``: contains the following MongoDB
        database tools:

        - `~bin.mongodump`
        - `~bin.mongorestore`
        - `~bin.bsondump`
        - `~bin.mongoimport`
        - `~bin.mongoexport`
        - `~bin.mongostat`
        - `~bin.mongotop`
        - `~bin.mongofiles`

      - ``{+package-name-enterprise+}-database-tools-extra``: contains
        the following MongoDB support tools:

        - `~bin.mongoldap`
        - `~bin.mongokerberos`
        - `install-compass` script
        - ``mongodecrypt`` binary

.. toctree::
   :hidden:
   :titlesonly:

   Install using .tgz Tarball </tutorial/install-mongodb-enterprise-on-red-hat-tarball>
