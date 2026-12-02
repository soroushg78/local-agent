.. _csfle-reference-libmongocrypt:

# Install libmongocrypt for CSFLE

## Overview

Learn how to install ``libmongocrypt``, a `core component`
of {+csfle+}.

The ``libmongocrypt`` library performs encryption and decryption, and
manages communication between the driver and the {+kms-long+} ({+kms-abbr+}). 

> **Note:** 

   Do not build ``libmongocrypt`` from source. Install and verify the package by following the steps on this page.

## Steps

Select your operating system for installation steps.

.. composable-tutorial::
   :options: operating-system, linux-distribution
   :defaults: linux, amazon

   .. selected-content::
      :selections: macos, None

      To install on macOS:

      .. procedure::

         .. include:: /includes/queryable-encryption/tutorials/steps-install-libmongocrypt-macos.rst

   .. selected-content::
      :selections: windows, None

      To install on Windows:

      .. procedure::

         .. include:: /includes/queryable-encryption/tutorials/steps-install-libmongocrypt-windows.rst
   
   .. selected-content::
      :selections: linux, amazon

      To install on Amazon Linux:

      .. procedure::

         .. include:: /includes/queryable-encryption/tutorials/steps-install-libmongocrypt-amazon.rst

   .. selected-content::
      :selections: linux, debian

      To install on Debian:

      .. procedure::

         .. include:: /includes/queryable-encryption/tutorials/steps-install-libmongocrypt-debian.rst

   .. selected-content::
      :selections: linux, red-hat

      To install on Red Hat Enterprise Linux:

      .. procedure::

         .. include:: /includes/queryable-encryption/tutorials/steps-install-libmongocrypt-red-hat.rst

   .. selected-content::
      :selections: linux, suse

      To install on Suse:

      .. procedure::   
         
         .. include:: /includes/queryable-encryption/tutorials/steps-install-libmongocrypt-suse.rst

   .. selected-content::
      :selections: linux, ubuntu

      To install on Ubuntu:

      .. procedure::

         .. include:: /includes/queryable-encryption/tutorials/steps-install-libmongocrypt-ubuntu.rst
