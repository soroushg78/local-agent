.. highlight:: pycon+sql

==================

# ORM Querying Guide

This section provides an overview of emitting queries with the
SQLAlchemy ORM using :term:`2.0 style` usage.

Readers of this section should be familiar with the SQLAlchemy overview
at `unified_tutorial`, and in particular most of the content here expands
upon the content at `tutorial_selecting_data`.

.. admonition:: For users of SQLAlchemy 1.x

    In the SQLAlchemy 2.x series, SQL SELECT statements for the ORM are
    constructed using the same `_sql.select` construct as is used in
    Core, which is then invoked in terms of a `_orm.Session` using the
    `_orm.Session.execute` method (as are the `_sql.update` and
    `_sql.delete` constructs now used for the
    `orm_expression_update_delete` feature). However, the legacy
    `_query.Query` object, which performs these same steps as more of an
    "all-in-one" object, continues to remain available as a thin facade over
    this new system, to support applications that were built on the 1.x series
    without the need for wholesale replacement of all queries. For reference on
    this object, see the section `query_api_toplevel`.

    :maxdepth: 3

    select
    inheritance
    dml
    columns
    relationships
    api
    query
