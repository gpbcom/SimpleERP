from __future__ import annotations

# Standard library imports
from contextlib import asynccontextmanager
from contextvars import ContextVar
from logging import Logger, getLogger
from pathlib import Path
from typing import AsyncIterator, ClassVar, Optional

# Third-party imports
import sqlalchemy
from sqlalchemy.engine import URL, make_url
from sqlalchemy.exc import DBAPIError, SQLAlchemyError
from sqlalchemy.exc import TimeoutError as PoolTimeoutError
from sqlalchemy.ext.asyncio import AsyncConnection, AsyncEngine, create_async_engine

# First-party imports
from common_storage_lib.database.exceptions import (
    SEDatabaseError,
    SEDatabaseNotAnsweringError,
    SEDatabaseNotOpenError,
    SEDatabaseRefusedError,
    SEDatabaseSettingsError,
)
from erp_models.configuration.platform.database import DatabaseConfig


class Database:
    """The PostgreSQL database of the service: its pooled asynchronous engine and its transactions (D593).

    Attributes:
        DRIVER (ClassVar[str]): The SQLAlchemy driver name, psycopg 3.
        config (DatabaseConfig): Where the database is and how the pool is sized.
        secrets_dir (Path): The folder of the password files.
        engine (Optional[AsyncEngine]): The pooled engine, ``None`` until ``open`` and after ``close``.
        current (ContextVar[Optional[AsyncConnection]]): The connection of the transaction open in the current task.
        logger (Logger): Logger instance.

    Notes:
        - **The password is read when the pool opens**, without the line break that ends its file, and never kept in
          a field, logged or shown in an error.
        - ``hide_parameters`` keeps the values of a statement out of the text of a SQLAlchemy error.
        - The open transaction is kept in a ``ContextVar`` of the instance, so two tasks never share a connection.
        - Migrations belong to ``DatabaseJob``, not to this class.
        - ``sync_engine`` builds the pooled synchronous engine of the migrator and of the outbox.
    """

    DRIVER: ClassVar[str] = "postgresql+psycopg"

    def __init__(self, config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the database, without connecting.

        Args:
            config (DatabaseConfig): Where the database is and how the pool is sized.
            secrets_dir (Path): The folder of the password files.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.config = config
        self.secrets_dir = secrets_dir
        self.engine: Optional[AsyncEngine] = None
        self.current: ContextVar[Optional[AsyncConnection]] = ContextVar("database-connection", default=None)

    ############################
    # Internal Helpers Methods #
    ############################

    def _password(self) -> str:
        """Read the service password from the secrets folder.

        Returns:
            str: The password, without the line break that ends its file.

        Raises:
            SEDatabaseNotOpenError: When the file cannot be read.
        """
        path = self.secrets_dir / self.config.service_password_key
        try:
            return path.read_text(encoding="utf-8").removesuffix("\n")
        except OSError as error:
            self.logger.error("Cannot read the database password file: %s.", type(error).__name__)
            raise SEDatabaseNotOpenError("Cannot open the database: the password file is unreadable.") from error

    def _require_engine(self) -> AsyncEngine:
        """Return the engine, which must be open.

        Returns:
            AsyncEngine: The pooled engine.

        Raises:
            SEDatabaseNotOpenError: When the database is not open.
        """
        if self.engine is None:
            self.logger.error("The database is not open.")
            raise SEDatabaseNotOpenError("The database is not open.")
        return self.engine

    def _translate(self, error: SQLAlchemyError, connecting: bool) -> SEDatabaseError:
        """Turn a SQLAlchemy error into a database error, which the caller logs and raises.

        Args:
            error (SQLAlchemyError): The error caught.
            connecting (bool): Whether the error came while a connection was being obtained.

        Returns:
            SEDatabaseError: ``SEDatabaseNotAnsweringError`` for a connection or a timeout failure, else
                ``SEDatabaseRefusedError``.
        """
        invalidated = isinstance(error, DBAPIError) and error.connection_invalidated
        if connecting or invalidated or isinstance(error, PoolTimeoutError):
            self.logger.debug("The database does not answer.")
            return SEDatabaseNotAnsweringError("The database cannot be reached or does not answer in time.")
        self.logger.debug("The database refused a statement.")
        return SEDatabaseRefusedError("The database refused a statement.")

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def sync_engine(cls, database_url: str, isolation_level: str) -> sqlalchemy.Engine:
        """Build a pooled synchronous psycopg 3 engine, without connecting.

        Args:
            database_url (str): The URL, ``postgresql://`` or ``postgresql+psycopg://``.
            isolation_level (str): The isolation level of every connection.

        Returns:
            sqlalchemy.Engine: The engine, which the caller disposes.

        Raises:
            SEDatabaseSettingsError: When the URL is malformed or is not a PostgreSQL one.

        Notes:
            - **The URL is never kept nor logged, and a malformed one is refused without its cause**, for its password.
            - ``prepare_threshold`` is ``None`` because a pooler in transaction mode may stand before PostgreSQL.
        """
        logger = getLogger(__name__)
        logger.info("Start building a synchronous database engine.")
        url: Optional[URL] = None
        try:
            url = make_url(database_url)
        except (SQLAlchemyError, ValueError) as error:
            logger.debug("The database URL was refused: %s.", type(error).__name__)
        if url is None:
            logger.error("Cannot read the database URL: it is malformed.")
            raise SEDatabaseSettingsError("Cannot read the database URL: it is malformed.")
        if url.get_backend_name() != "postgresql":
            logger.error("The database URL is not a PostgreSQL one.")
            raise SEDatabaseSettingsError("The database URL is not a PostgreSQL one.")
        try:
            engine = sqlalchemy.create_engine(
                url.set(drivername=cls.DRIVER),
                pool_pre_ping=True,
                hide_parameters=True,
                isolation_level=isolation_level,
                connect_args={"prepare_threshold": None},
            )
        except SQLAlchemyError as error:
            logger.error("Cannot build the database engine: %s.", type(error).__name__)
            raise SEDatabaseSettingsError("Cannot build the database engine.") from error
        logger.debug("Built a synchronous database engine.")
        return engine

    async def open(self) -> None:
        """Open the pool with the service user, without connecting before the first use.

        Raises:
            SEDatabaseNotOpenError: When the password file cannot be read.
        """
        self.logger.info("Start opening the database %s on %s.", self.config.name, self.config.host)
        if self.engine is not None:
            self.logger.debug("The database is already open.")
            return
        url = URL.create(
            self.DRIVER,
            username=self.config.service_user,
            password=self._password(),
            host=self.config.host,
            port=self.config.port,
            database=self.config.name,
        )
        self.engine = create_async_engine(
            url,
            pool_size=self.config.pool_size,
            pool_timeout=self.config.pool_timeout_s,
            pool_pre_ping=True,
            hide_parameters=True,
            connect_args={"connect_timeout": self.config.connect_timeout_s},
        )
        self.logger.info("Opened the database %s.", self.config.name)

    async def close(self) -> None:
        """Close the pool, which is safe after a failed open and when called twice."""
        self.logger.info("Start closing the database %s.", self.config.name)
        engine = self.engine
        self.engine = None
        if engine is not None:
            await engine.dispose()
        self.logger.info("Closed the database %s.", self.config.name)

    @asynccontextmanager
    async def transaction(self) -> AsyncIterator[None]:
        """Run the work of the block in one transaction, committed when it ends well.

        Yields:
            None: Once the transaction is open.

        Notes:
            - A nested call joins the open transaction of the current task, and commits nothing itself.
            - A failure anywhere in the outermost block rolls everything back.
        """
        self.logger.info("Start a database transaction.")
        if self.current.get() is not None:
            self.logger.debug("Join the open transaction.")
            yield
            return
        async with self.connection() as connection:
            token = self.current.set(connection)
            try:
                yield
            finally:
                self.current.reset(token)

    @asynccontextmanager
    async def connection(self) -> AsyncIterator[AsyncConnection]:
        """Give a connection, in the open transaction or in one of its own that it commits.

        Yields:
            AsyncConnection: The connection to run statements on.

        Raises:
            SEDatabaseNotOpenError: When the database is not open.
            SEDatabaseNotAnsweringError: When the server cannot be reached or times out.
            SEDatabaseRefusedError: When the server refuses a statement.
        """
        self.logger.info("Start getting a database connection.")
        joined = self.current.get()
        if joined is not None:
            try:
                yield joined
            except SQLAlchemyError as error:
                self.logger.error("A statement failed in the open transaction: %s.", type(error).__name__)
                raise self._translate(error, False) from error
            return
        engine = self._require_engine()
        try:
            connection = await engine.connect()
        except SQLAlchemyError as error:
            self.logger.error("Cannot get a database connection: %s.", type(error).__name__)
            raise self._translate(error, True) from error
        try:
            async with connection.begin():
                yield connection
        except SQLAlchemyError as error:
            self.logger.error("A database statement failed: %s.", type(error).__name__)
            raise self._translate(error, False) from error
        finally:
            await connection.close()
