.. _install-enterprise-macos:

# Install MongoDB Enterprise on macOS

.. |arrow| unicode:: U+27A4
.. |edition| replace:: Enterprise
.. |distro-name| replace:: macOS
.. |package-manager| replace:: ``brew``
.. |executable-name| replace:: ``mongod``
.. |mdb-download-link| replace:: `MongoDB Download Center <https://www.mongodb.com/try/download/enterprise/>`__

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
macOS using the third-party `Homebrew <https://brew.sh>`__
package manager.

Installing MongoDB through Homebrew also installs the :dbtools:`MongoDB
Database Tools </>`. See `brew-installs-dbtools` for more
information.

## Considerations

### Platform Support

MongoDB {+version+} Enterprise Edition supports macOS 15 or later, and
requires a Haswell or newer CPU architecture.

For more information, see `prod-notes-supported-platforms`.

### Production Notes

Before deploying MongoDB in a production environment, see the
`/administration/production-notes` document for
performance considerations and configuration recommendations.

## Before You Begin

Ensure your system meets each of the following prerequisites. You only
need to perform each prerequisite step once on your system. If you
have already performed the prerequisite steps as part of an earlier
MongoDB installation using Homebrew, you can skip to the
`installation procedure`.

### Install Xcode Command-line Tools

Homebrew requires the Xcode command-line tools from Apple's Xcode.

To install the Xcode command-line tools, run the following command:

```zsh
xcode-select --install
```

### Install Homebrew

macOS does not include the Homebrew ``brew`` package by default.

To install Homebrew, use the official `Homebrew
<https://brew.sh/#install>`_ installation instructions.

## Install MongoDB Enterprise Edition

To install MongoDB |edition| Edition using Homebrew, complete the
following steps:

.. procedure::
   :style: normal

   .. step:: Add the MongoDB Homebrew tap.

      The `MongoDB Homebrew <https://github.com/mongodb/homebrew-brew>`_
      tap makes the official MongoDB and Database Tools Homebrew
      formulae available on your system.

      To add the MongoDB Homebrew tap, run the following command:

      .. code-block:: bash

         brew tap mongodb/brew

      Then, mark the tap as trusted:

      .. code-block:: bash

         brew trust mongodb/brew

      If you have already done this for a previous installation of
      MongoDB, you can skip this step.

   .. step:: Update Homebrew.

      To update Homebrew and all existing formulae, run the following
      command:

      .. code-block:: bash

         brew update

   .. step:: Install MongoDB Enterprise.

      To install MongoDB Enterprise, run the following command:

      .. code-block:: bash

         brew install mongodb-enterprise@{+version+}

> **Note:** 

   Alternatively, you can specify a previous version of MongoDB if
   desired. You can also maintain multiple versions of MongoDB side by
   side in this manner.

> **Note:** 

   If you have previously installed an older version of the formula, you
   may encounter a ``ChecksumMismatchError``. To resolve, see
   `troubleshooting-checksumerror`.

## Run MongoDB Enterprise Edition

Follow these steps to run MongoDB |edition| Edition. These instructions
assume that you are using the default settings.

You can run MongoDB as a macOS service using ``brew``, or you can run
MongoDB manually as a background process.

> **Note:** 

   .. include:: /includes/installation/ulimit-macos-brew-note.rst

   See `Ulimit Settings` for more information.

- To run MongoDB (that is, the `~bin.mongod` process) **as a
  macOS service**, run:

  .. code-block:: bash

     brew services start mongodb-enterprise@{+version+}

  To stop a `~bin.mongod` running as a macOS service, use the
  following command as needed:

  .. code-block:: bash

     brew services stop mongodb-enterprise@{+version+}

- To run `~bin.mongod` **manually as a background process**
  using a config file:

  - If your deployment does not use :ref:`TLS connections
    <configure-mongod-mongos-for-tls-ssl>`, use the ``--fork`` option:

    - For macOS running on Intel processors, run:

      .. code-block:: bash

         mongod --config /usr/local/etc/mongod.conf --fork

    - For macOS running on `Apple Silicon processors
      <https://support.apple.com/en-us/HT211814>`__, run:

      .. code-block:: bash

         mongod --config /opt/homebrew/etc/mongod.conf --fork

  - If your deployment uses :ref:`TLS connections
    <configure-mongod-mongos-for-tls-ssl>`, use `GNU Screen
    <https://www.gnu.org/software/screen/>`_.

    - For macOS running on Intel processors:

      .. procedure::
         :style: normal 

         .. step:: Start your screen.

            .. code-block:: bash

               screen -S <name-of-screen>

         .. step:: Start ``mongod``.

            .. code-block:: bash

               mongod --config /usr/local/etc/mongod.conf 

         .. step:: Detach from screen.

            Detach from your screen by typing ``Ctrl+a``, then
            clicking ``d``.

         .. step:: View all active screens.

            .. code-block:: bash

               screen -ls

    - For macOS running on `Apple Silicon processors
      <https://support.apple.com/en-us/HT211814>`__:

      .. procedure::
         :style: normal 

         .. step:: Start your screen.

            .. code-block:: bash

               screen -S <name-of-screen>

         .. step:: Start ``mongod``.

            .. code-block:: bash

               mongod --config /opt/homebrew/etc/mongod.conf

         .. step:: Detach from screen.

            Detach from your screen by typing ``Ctrl+a``, then
            clicking ``d``.

         .. step:: View all active screens.

            .. code-block:: bash

               screen -ls

- To run ``mongod`` **manually as a background process** specifying 
  :option:`--dbpath <mongod --dbpath>` and :option:`--logpath
  <mongod --logpath>` on the command line, run:

  .. code-block:: bash

     mongod --dbpath /path/to/dbdir --logpath /path/to/mongodb.log --fork

  To stop a `~bin.mongod` running as a background process,
  connect to the `~bin.mongod` using :mongosh:`mongosh </>`,
  and issue the `shutdown` command as needed.

Both methods use the :file:`mongod.conf` file created
during the install. You can add your own MongoDB
`configuration options` to
this file as well.

> **Note:** macOS Prevents ``mongod`` From Opening

   .. include:: /includes/extracts/macos-prevent-launch-mongod.rst

To verify that MongoDB is running, perform one of the following:

- If you started MongoDB **as a macOS service**:

  .. code-block:: bash

     brew services list

  You should see the service ``mongodb-enterprise`` listed as
  ``started``.

- If you started MongoDB **manually as a background process**:

  .. code-block:: bash

     ps aux | grep -v grep | grep mongod

  You should see your ``mongod`` process in the output.

You can also view the log file to see the current status of your
``mongod`` process: ``/usr/local/var/log/mongodb/mongo.log``.

### Connect and Use MongoDB

To begin using MongoDB, connect `~bin.mongosh` to the
running instance. From a new terminal, issue the following:

```bash
mongosh
```

For information on CRUD (Create, Read, Update, Delete) operations, see:

- `write-op-insert`
- `read-operations-queries`
- `write-op-update`
- `write-op-delete`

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

.. toctree::
   :hidden:

   Install using .tgz Tarball </tutorial/install-mongodb-enterprise-on-os-x-tarball>

### Included Binaries

The installation includes the following binaries:

- The `~bin.mongod` server
- The `~bin.mongos` sharded cluster query router
- The MongoDB Shell, `~bin.mongosh`

> **Note:** 

   The installation also includes the :dbtools:`MongoDB Database Tools
   </>`. See `brew-installs-dbtools` for more information.

### File Paths

In addition, the installation creates the following files and
directories at the location specified below, depending on your Apple
hardware:

See `Apple's documentation <https://support.apple.com/en-us/HT211814>`__
for the current list of Apple hardware using the Apple Silicon processor. You 
can also run the following command to check where ``brew`` has installed
these files and directories:

```bash
brew --prefix
```
