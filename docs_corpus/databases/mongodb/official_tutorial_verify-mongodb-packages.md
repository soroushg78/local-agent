.. This page is hidden from the TOC and search indexing.

:orphan:

.. _verify-integrity-mongodb-packages:

# Verify Integrity of MongoDB Packages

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

.. |checkmark| unicode:: U+2713

.. The MongoDB release team digitally signs all software packages to
.. certify that a particular MongoDB package is a valid and unaltered
.. MongoDB release. Before installing MongoDB, you should validate the 
.. package using either the provided PGP signature or SHA-256 checksum.

.. PGP signatures provide the strongest guarantees by checking both the
.. authenticity and integrity of a file to prevent tampering.

.. Cryptographic checksums only validate file integrity to prevent network
.. transmission errors.

.. Verify Linux/macOS Packages
.. ---------------------------

.. Use PGP/GPG
.. ~~~~~~~~~~~

.. MongoDB signs each release branch with a different PGP key. The public 
.. key files for each release branch are available for download from the 
.. `key server <https://pgp.mongodb.com/>`_ in both textual ``.asc`` and binary 
.. ``.pub`` formats.

.. .. include:: /includes/steps/install-verify-files-pgp.rst

.. Use SHA-256
.. ~~~~~~~~~~~

.. .. include:: /includes/steps/install-verify-files-sha.rst

.. Verify Windows Packages
.. -----------------------

.. The following procedure verifies the MongoDB binary against its SHA256 key.

.. .. include:: /includes/steps/install-verify-files-windows.rst
