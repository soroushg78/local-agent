.. _install-enterprise-windows-zip:

# Install MongoDB Enterprise on Windows From a Zip File

.. |arrow| unicode:: U+27A4
.. |edition| replace:: Enterprise
.. |distro-name| replace:: Windows
.. |executable-name| replace:: ``mongod.exe``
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

Use this tutorial to install MongoDB {+version+} |edition| Edition on
Windows by downloading and extracting the zip file.

:products:`MongoDB Enterprise Edition</mongodb-enterprise-advanced>`
is available on select platforms and contains support for features
related to security and monitoring.

### MongoDB Version

This tutorial installs MongoDB {+version+} |edition| Edition. To install
a different version of MongoDB |edition|, use the version drop-down menu
in the sidebar and select the documentation for that version.

### Installation Method

This tutorial installs MongoDB on Windows by extracting from a zip
file. You can also install MongoDB on Windows using these methods:

- `Install MongoDB using msiexec.exe`

- `Install MongoDB using the MSI Installer`

## Considerations

### MongoDB Shell, ``mongosh``

The MongoDB Shell (:mongosh:`mongosh </>`) is not installed with
MongoDB Server. You need to follow the :mongosh:`mongosh
installation instructions </install>` to download and install
:mongosh:`mongosh </>` separately.

### Platform Support

MongoDB {+version+} Enterprise Edition supports the following
:red:`64-bit` versions of Windows on x86_64 architecture:

- Windows Server 2022

- Windows 11

MongoDB only supports the 64-bit versions of these platforms.

For more information, see `prod-notes-supported-platforms`.

> **Note:** 

   MongoDB is not supported on Windows Subsystem for Linux (WSL). To
   run MongoDB on Linux, use a supported Linux system.

### Virtualization

Oracle offers `experimental support
<https://docs.oracle.com/en/virtualization/virtualbox/6.0/admin/hyperv-support.html>`__
for VirtualBox on Windows hosts where Hyper-V is running. However,
Microsoft does not support `VirtualBox on Hyper-V
<https://docs.microsoft.com/en-us/troubleshoot/windows-client/application-management/virtualization-apps-not-work-with-hyper-v>`__.

Disable Hyper-V if you want to install MongoDB on Windows using VirtualBox.

### Production Notes

Before deploying MongoDB in a production environment, see the
`/administration/production-notes` document for
performance considerations and configuration recommendations.

### Full Time Diagnostic Data Capture

MongoDB logs diagnostic data to assist with troubleshooting. For
details, see `Full Time Diagnostic Data Capture`.

On Windows, to collect system data such as disk, CPU, and memory, FTDC 
requires Microsoft access permissions from the following groups:

- Performance Monitor Users

- Performance Log Users

If the user running `mongod` and :binary:`mongos
<bin.mongos>` is not an administrator, add them to these groups to log
FTDC data. For more information, see the `Microsoft documentation <https://learn.microsoft.com/en-us/windows/win32/perfctrs/restricting-access-to-performance-extension--dlls>`_.

## Install MongoDB Enterprise Edition

### Procedure

Follow these steps to install MongoDB |edition| Edition from the zip file.

.. Install on MongoDB Community/Enterprise Editon on Windows (Zip)

.. procedure::
   :style: normal

   .. step:: Download the zip file.

      .. include:: /includes/deploy/windows-zip-download.rst

   .. step:: Extract the MongoDB files.

      .. include:: /includes/deploy/windows-extract.rst

   .. step:: (Optional) Create the configuration file.

      .. include:: /includes/deploy/windows-config.rst

   .. step:: Create required and optional directories.

      .. include:: /includes/deploy/windows-create-dirs.rst

## Configure MongoDB Enterprise Edition as a Windows Service

You can install and configure MongoDB as a :guilabel:`Windows Service`.
Follow these steps:

1. Add ``<install directory>\bin`` to your ``PATH`` environment
   variable.

#. Open a Windows Command prompt as an :guilabel:`Administrator`,
   change to your MongoDB install directory, and run ``mongod`` with
   the ``--dbpath``, ``--logpath`` and ``--install`` parameters. For
   example, the following command installs MongoDB as a service that
   uses ``C:\data\db`` for its data location and ``C:\data\log.txt``
   for the log file:

   .. code-block:: bat

      mongod --dbpath=C:\data\db --logpath=C:\data\log.txt --install

## Start MongoDB Enterprise Edition as a Windows Service

To manually start or restart the MongoDB service, use the Services console:

#. From the Services console, locate the MongoDB service.

#. Right-click on the MongoDB service and click :guilabel:`Start`.

You can also manually manage the service from the command line. To
start the MongoDB service from the command line, open a `Windows
command prompt/interpreter
<https://docs.microsoft.com/en-us/windows-server/administration/windows-
commands/cmd>`__ (``cmd.exe``) as an :guilabel:`Administrator`, and
run the following command:

## Stop MongoDB Enterprise Edition as a Windows Service

To stop or pause the MongoDB service, use the Services console:

#. From the Services console, locate the MongoDB service.

#. Right-click on the MongoDB service and click :guilabel:`Stop` or
   :guilabel:`Pause`.

You can also manage the service from the command line. To stop the
MongoDB service from the command line, open a `Windows command
prompt/interpreter
<https://docs.microsoft.com/en-us/windows-server/administration/windows-
commands/cmd>`__ (``cmd.exe``) as an :guilabel:`Administrator`, and
run the following command:

```bat
net stop MongoDB
```

## Remove MongoDB Enterprise Edition as a Windows Service

To remove the MongoDB service, first use the Services console to stop
the service. Then open a `Windows command prompt/interpreter
<https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/cmd>`__
(``cmd.exe``) as an :guilabel:`Administrator`, and run the following
command:

```bat
sc.exe delete MongoDB
```

## Start MongoDB Enterprise Edition from the Command Interpreter

Open a `Windows command prompt/interpreter
<https://docs.microsoft.com/en-us/windows-server/administration/windows-
commands/cmd>`__ (``cmd.exe``) as an :guilabel:`Administrator`.

> **Note:** 

   You must open the command interpreter as an
   :guilabel:`Administrator`.

## Additional Considerations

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

### Point Releases and ``.msi``

If you installed MongoDB with the Windows installer (``.msi``), the
``.msi`` automatically upgrades within the :ref:`same release series
<release-version-numbers>`, such as 7.2.1 to 7.2.2.

Upgrading a full release series, such as 6.0 to 7.0, requires a new
installation.

### Add MongoDB binaries to the System PATH

All command-line examples in this tutorial use absolute paths to the
MongoDB binaries. You can add ``C:\Program
Files\MongoDB\Server\{+version+}\bin`` to your System ``PATH`` to omit
the full path to the MongoDB binaries.
