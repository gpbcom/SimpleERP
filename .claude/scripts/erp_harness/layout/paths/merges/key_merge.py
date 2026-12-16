from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Callable, Dict, List, Mapping, Optional


class KeyMerge:
    """The merge of two versions of an ordered list of named entries, one entry at a time.

    Attributes:
        logger (Logger): Logger instance.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the merge.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _order[T](
        self, base: Mapping[str, T], ours: Mapping[str, T], theirs: Mapping[str, T], kept: Mapping[str, T]
    ) -> List[str]:
        """Return the order of the entries kept.

        Args:
            base (Mapping[str, T]): The entries both started from.
            ours (Mapping[str, T]): The ticket's entries.
            theirs (Mapping[str, T]): The entries of ``develop``.
            kept (Mapping[str, T]): The entries the merge keeps, in any order.

        Returns:
            List[str]: The names in the order of ``develop``, each one the ticket added after the one it follows and
            after those ``develop`` added there.
        """
        order = [name for name in theirs if name in kept]
        previous: Optional[str] = None
        for name in ours:
            if name in kept and name not in order:
                place = order.index(previous) + 1 if previous else 0
                while place < len(order) and order[place] not in base and order[place] not in ours:
                    place += 1
                order.insert(place, name)
            previous = name if name in order else previous
        self.logger.debug("Ordered %d entries.", len(order))
        return order

    ############################
    # Publicly Exposed Methods #
    ############################

    def merged[T](
        self,
        base: Mapping[str, T],
        ours: Mapping[str, T],
        theirs: Mapping[str, T],
        both: Optional[Callable[[T, T, T], Optional[T]]] = None,
    ) -> Optional[Dict[str, T]]:
        """Merge the entries of two versions.

        Args:
            base (Mapping[str, T]): The entries both started from, by name.
            ours (Mapping[str, T]): The ticket's entries.
            theirs (Mapping[str, T]): The entries of ``develop``.
            both (Optional[Callable[[T, T, T], Optional[T]]]): Merges an entry of the base that both versions changed,
                given its base, ours and theirs, or returns ``None`` when it cannot.

        Returns:
            Optional[Dict[str, T]]: The entries in order, or ``None`` when a person must merge one of them.
        """
        kept: Dict[str, T] = {}
        for name in {*base, *ours, *theirs}:
            before, mine, other = base.get(name), ours.get(name), theirs.get(name)
            entry = other if mine in (before, other) else mine
            if mine != other and before not in (mine, other):
                complete = before is not None and mine is not None and other is not None
                entry = both(before, mine, other) if both and complete else None
                if entry is None:
                    self.logger.info("Both versions changed the entry %s: a person merges it.", name)
                    return None
            if entry is not None:
                kept[name] = entry
        return {name: kept[name] for name in self._order(base, ours, theirs, kept)}
