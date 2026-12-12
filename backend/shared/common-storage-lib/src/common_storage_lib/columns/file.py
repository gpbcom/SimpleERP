from __future__ import annotations

# Third-party imports
from sqlalchemy import BigInteger, Text
from sqlalchemy.orm import Mapped, mapped_column


class FileColumns:
    """The columns of a kept file: its address, its size and its hash.

    Attributes:
        s3_url (str): The address of the file, ``s3://<bucket>/<key>``.
        file_size_bytes (int): The size of the file, in bytes.
        file_sha256 (str): The hash of the file, to prove that it has not changed.
    """

    s3_url: Mapped[str] = mapped_column(Text, nullable=False)
    file_size_bytes: Mapped[int] = mapped_column(BigInteger, nullable=False)
    file_sha256: Mapped[str] = mapped_column(Text, nullable=False)
