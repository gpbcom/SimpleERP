from __future__ import annotations

# First-party imports
from common_storage_lib.database.database import Database as LibraryDatabase


class Database(LibraryDatabase):
    """The PostgreSQL database of the DevOps service, the library's database under the name the service imports."""
