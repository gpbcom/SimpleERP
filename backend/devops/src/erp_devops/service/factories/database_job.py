from __future__ import annotations

# Standard library imports
from logging import Logger
from pathlib import Path
from typing import Optional

# First-party imports
from erp_devops.service.factories.runnable import RunnableFactory
from erp_devops.service.jobs.database_job import DatabaseJob
from erp_models.configuration.platform.database_choice import DatabaseChoice


class DatabaseJobFactory(RunnableFactory[DatabaseJob]):
    """Build the job that migrates and opens the DevOps database.

    Attributes:
        choice (DatabaseChoice): The database the service names in its configuration.
        secrets_dir (Path): The folder of the password files.
        logger (Logger): Logger instance.

    Notes:
        **It is the only place that calls the constructor of ``DatabaseJob``.**
    """

    def __init__(self, choice: DatabaseChoice, secrets_dir: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the factory.

        Args:
            choice (DatabaseChoice): The database the service names in its configuration.
            secrets_dir (Path): The folder of the password files.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.choice = choice
        self.secrets_dir = secrets_dir

    ############################
    # Publicly Exposed Methods #
    ############################

    def create(self) -> DatabaseJob:
        """Build a new database job, not yet initialised.

        Returns:
            DatabaseJob: The job.
        """
        self.logger.debug("Creating the database job of %s.", self.choice.name)
        return DatabaseJob(self.choice, self.secrets_dir)
