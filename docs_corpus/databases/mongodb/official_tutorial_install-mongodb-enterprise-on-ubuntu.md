.. _install-mdb-enterprise-ubuntu:

# Install MongoDB Enterprise Edition on Ubuntu

                 

.. |arrow| unicode:: U+27A4
.. |edition| replace:: Enterprise
.. |package-name| replace:: ``{+package-name-enterprise+}``
.. |distro-name| replace:: Ubuntu
.. |package-manager| replace:: ``apt``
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
LTS (long-term support) releases of Ubuntu Linux using the APT 
package manager.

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
:red:`64-bit` Ubuntu LTS (long-term support) releases on
`x86_64` architecture:

- 26.04 :abbr:`LTS (Long Term Support)` ("Resolute")

- 24.04 :abbr:`LTS (Long Term Support)` ("Noble")

- 22.04 :abbr:`LTS (Long Term Support)` ("Jammy")

MongoDB only supports the 64-bit versions of these platforms. To
determine which Ubuntu release your host is running, run the following
command on the host's terminal:

```bash
cat /etc/lsb-release
```

MongoDB {+version+} Enterprise Edition on Ubuntu also supports the
`ARM64` architecture on
select platforms.

See `prod-notes-supported-platforms` for more information.

For earlier MongoDB Enterprise versions that support Ubuntu 16.04
POWER/PPC64LE:

Due to a lock elision bug present in older versions
of the ``glibc`` package on Ubuntu 16.04 for POWER, you must
upgrade the ``glibc`` package to at least ``glibc 2.23-0ubuntu5``
before running MongoDB. Systems with older versions of the
``glibc`` package will experience database server crashes and
misbehavior due to random memory corruption, and are unsuitable
for production deployments of MongoDB

### Production Notes

Before deploying MongoDB in a production environment, see the
`/administration/production-notes` document for
performance considerations and configuration recommendations.

.. _enterprise-official-packages:
             

### Official MongoDB Packages

To install MongoDB |edition| on your |distro-name| system, these
instructions will use the official |package-name| package, which is
maintained and supported by MongoDB Inc. The official |package-name|
package always contains the latest version of MongoDB and is available
from its own dedicated repo.

> **Note:** 

   The ``mongodb`` package provided by |distro-name| is **not**
   maintained by MongoDB Inc. and conflicts with the official
   |package-name| package. If you already installed the ``mongodb``
   package on your |distro-name| system, you **must** first uninstall
   the ``mongodb`` package before proceeding with these instructions.

See `ubuntu-enterprise-package-content` for the complete list of
official packages.

.. _install-enterprise-ubuntu-pkg:

## Install MongoDB Enterprise Edition

Follow these steps to install MongoDB |edition| Edition using the APT 
package manager.

> **Note:** 

   .. include:: /includes/install-mongodb-apt-get-commands.rst

For help with troubleshooting errors encountered while installing
MongoDB on Ubuntu, see our
`troubleshooting` guide.

## Run MongoDB Enterprise Edition

.. |mongod-user| replace:: ``mongodb``
.. |mongod-datadir| replace:: ``/var/lib/mongodb``

By default, a MongoDB instance stores:

- its data files in |mongod-datadir|

- its log files in ``/var/log/mongodb``

If you installed using the package manager, these default directories are
created during installation.

If you installed manually by downloading the tarballs, create
the directories using ``mkdir -p <directory>`` or ``sudo mkdir -p
<directory>`` depending on the user that will run MongoDB. See your
linux man pages for information on ``mkdir`` and ``sudo``.

By default, MongoDB runs using the |mongod-user| user account. If you
change the user that runs the MongoDB process, you **must** also modify
the permission to the |mongod-datadir| and ``/var/log/mongodb``
directories to give this user access to these directories.

To specify a different log file directory and data file directory, edit
the :setting:`systemLog.path` and :setting:`storage.dbPath` settings in
the ``/etc/mongod.conf``. Ensure that the user running MongoDB has
access to these directories.

Most Unix-like operating systems limit the system resources that a
process may use. These limits may negatively impact MongoDB operation,
and should be adjusted. See `/reference/ulimit` for the recommended
settings for your platform. 

> **Note:** 

    .. include:: /includes/fact-ulimit-minimum.rst

### Procedure

Follow these steps to run MongoDB |edition| Edition on your system.
These instructions assume that you are using the official |package-name|
package, not the unofficial ``mongodb`` package provided by |distro-name|,
and are using the default settings.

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

### Upgrading MongoDB Enterprise Edition

When upgrading MongoDB |edition| Edition, ensure that you are using the `official packages`.
Specify the same version for each component as in this example:

```sh
VERSION=${VERSION} sudo apt-get install -y \
  mongodb-enterprise=${VERSION} \
  mongodb-enterprise-server=${VERSION} \
  mongodb-enterprise-mongos=${VERSION} \
  mongodb-enterprise-tools=${VERSION} \
  --allow-downgrades --allow-change-held-packages
```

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

.. _ubuntu-enterprise-package-content:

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

   Install using .tgz Tarball </tutorial/install-mongodb-enterprise-on-ubuntu-tarball>
