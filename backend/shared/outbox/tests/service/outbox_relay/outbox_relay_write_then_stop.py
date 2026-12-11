from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore


def main() -> None:
    """Write a synthetic change and its event in one transaction, commit, then stop before any relay runs.

    Notes:
        - The command line gives the database URL, then the schema.
        - The process ends with ``os._exit``, as a crash would, so that nothing closes cleanly.
    """
    spec = importlib.util.spec_from_file_location("relay_helpers", Path(__file__).with_name("helpers.py"))
    assert spec is not None
    assert spec.loader is not None
    helpers = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helpers)

    url, schema = sys.argv[1], sys.argv[2]
    store = PostgresOutboxStore(url, schema)
    connection = store.connect()
    store.create_table(connection)
    helpers.create_customers(connection, schema)
    helpers.write_change(connection, store, schema, 1, helpers.an_envelope("customer.created"))
    store.commit(connection)
    os._exit(0)


if __name__ == "__main__":
    main()
