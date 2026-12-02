==============================

# rs.stepDown() (mongosh method)

## Description

.. method:: rs.stepDown(stepDownSecs, secondaryCatchUpPeriodSecs)

   .. |command-method| replace:: method
   .. |stepdown-secs| replace:: ``stepDownSecs``
   .. |behavior-ref| replace:: `rs.stepDown-behavior`

   .. include:: /includes/stepdown-intro.rst

   .. |dbcommand| replace:: `replSetStepDown` command
   .. include:: /includes/fact-mongosh-shell-method-alt
   
   The `rs.stepDown()` method has the following parameters:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``stepDownSecs``
   
        - number
   
        - The number of seconds to step down the primary, during which time the
          stepdown member is ineligible for becoming primary. If you specify a
          non-numeric value, the command uses ``60`` seconds.
          
          The stepdown period starts from the time that the
          `~bin.mongod` receives the command. The stepdown period must
          be greater than the ``secondaryCatchUpPeriodSecs``.
          
          
   
      * - ``secondaryCatchUpPeriodSecs``
   
        - number
   
        - Optional. The number of seconds that ``mongod`` will wait for an
          electable secondary to catch up to the primary.
          
          When specified, ``secondaryCatchUpPeriodSecs`` 
          overrides the default wait time of ``10`` seconds.

## Compatibility

This method is available in deployments hosted in the following environments:

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

.. _rs.stepDown-behavior:

## Behavior

.. |force-option| replace:: \ 

.. |command-method-name| replace:: `rs.stepDown()`

### Concurrent Operations

### Availability of Eligible Secondaries

### Client Connections

### Writes During Stepdown

### Election Handoff
