.. _install-mdb-enterprise-amazon-linux-tgz:
.. _install-mdb-enterprise-amazon-tgz:

# Install MongoDB Enterprise on Amazon Linux (.tgz)

.. |arrow| unicode:: U+27A4
.. |edition| replace:: Enterprise
.. |package-name| replace:: ``{+package-name-enterprise+}``
.. |distro-name| replace:: Amazon
.. |package-manager| replace:: ``yum``
.. |executable-name| replace:: ``mongod``
.. |mdb-download-link| replace:: `MongoDB Download Center <https://www.mongodb.com/try/download/enterprise>`__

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

Use this tutorial to manually install MongoDB {+version+} |edition|
Edition on Amazon Linux using a downloaded ``.tgz`` tarball.

:products:`MongoDB Enterprise Edition</mongodb-enterprise-advanced>`
is available on select platforms and contains support for features
related to security and monitoring.

### Verify Linux Distribution

You can verify which Linux distribution you are running by running the
following command on the command-line:

```none
grep ^NAME  /etc/*release
```

The result should be **Amazon Linux** or **Amazon Linux AMI**. If using
a different Linux distribution, please see the
:ref:`install instructions for your platform
<install-enterprise-linux>`.

### MongoDB Version

This tutorial installs MongoDB {+version+} |edition| Edition. To install
a different version of MongoDB |edition|, use the version drop-down menu
in the sidebar and select the documentation for that version.

### Installation Method

While you can install MongoDB manually using a downloaded ``.tgz``
tarball as described in this document, MongoDB recommends using the
system package manager for your distribution. Package managers
automatically install all necessary dependencies, provide an example
``mongod.conf`` file and system service configurations, and simplify
future upgrade and maintenance tasks.

|arrow| See `Install MongoDB using the yum Package Manager` for instructions.

## Considerations

### MongoDB Shell, ``mongosh``

When you use the ``.tgz`` package to install the server, you need to
follow the :mongosh:`mongosh installation instructions </install>` to
download and install :mongosh:`mongosh </>` separately.

### Platform Support

MongoDB {+version+} Enterprise Edition supports the following
:red:`64-bit` Amazon Linux release on 
`x86_64` architecture:

- Amazon Linux 2023

MongoDB only supports the 64-bit versions of this platform.

MongoDB {+version+} Enterprise Edition on Amazon Linux also supports the
`ARM64` architecture on
select platforms.

See `prod-notes-supported-platforms` for more information.

### Production Notes

Before deploying MongoDB in a production environment, see the
`/administration/production-notes` document for
performance considerations and configuration recommendations.

.. _install-amazon-from-tarball:

## Install MongoDB Enterprise Edition

### Prerequisites

Use the following command to install the required dependencies for the
MongoDB |edition| ``.tgz`` tarball:

### Procedure

Follow these steps to manually install MongoDB |edition| Edition from
the ``.tgz``.

.. Installation Procedure for Linux .tar.gz
.. procedure::
   :style: normal

   .. step:: Download the tarball.

      .. include:: /includes/deploy/download-tar.rst

   .. step:: Extract the files.

      .. include:: /includes/deploy/extract-tar.rst

   .. step:: (Optional) Ensure binaries in PATH.

      .. include:: /includes/deploy/ensure-path.rst

   .. step:: (Optional) Install MongoDB Shell (mongosh).

      :mongosh:`Install </install>` ``mongosh`` then use the
      MongoDB Shell to connect to your deployment.

      .. include:: /includes/install-mongodb-shell-tarball.rst

## Run MongoDB Enterprise Edition

### ulimit Considerations

Most Unix-like operating systems limit the system resources that a
process may use. These limits may negatively impact MongoDB operation,
and should be adjusted. See `/reference/ulimit` for the recommended
settings for your platform. 

> **Note:** 

    .. include:: /includes/fact-ulimit-minimum.rst

.. |mongod-user| replace:: ``mongod``
.. |mongod-datadir| replace:: ``/var/lib/mongo``

### Directories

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
