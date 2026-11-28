from __future__ import annotations

from erp_devops.storage.config.exceptions.se_config_storage_error import SEConfigStorageError


class SEConfigFileUnreadableError(SEConfigStorageError):
    """Raised when a configuration file is missing, is not valid YAML or is not a mapping."""
