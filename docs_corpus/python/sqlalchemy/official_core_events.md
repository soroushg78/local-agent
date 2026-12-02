# Core Events

This section describes the event interfaces provided in
SQLAlchemy Core.
For an introduction to the event listening API, see `event_toplevel`.
ORM events are described in `orm_event_toplevel`.

.. autoclass:: sqlalchemy.event.base.Events
   :members:

## Connection Pool Events

.. autoclass:: sqlalchemy.events.PoolEvents
   :members:

.. autoclass:: sqlalchemy.events.PoolResetState
   :members:

## SQL Execution and Connection Events

.. autoclass:: sqlalchemy.events.ConnectionEvents
    :members:

.. autoclass:: sqlalchemy.events.DialectEvents
    :members:

## Schema Events

.. autoclass:: sqlalchemy.events.DDLEvents
    :members:

.. autoclass:: sqlalchemy.events.SchemaEventTarget
    :members:
