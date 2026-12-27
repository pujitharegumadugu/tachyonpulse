
"""
TachyonPulse - One-Shot Snapshot Trigger

Prevents repeated snapshot requests during the same
hung-process incident.
"""

from datetime import datetime, timezone
from threading import Lock
from uuid import uuid4
from typing import Callable, Optional


class SnapshotTrigger:

    def __init__(
        self,
        snapshot_callback: Callable[[dict], None]
    ):
        self.snapshot_callback = snapshot_callback

        self._lock = Lock()
        self._triggered = False
        self._last_snapshot = None

    def on_timeout(
        self,
        reason: str = "Health check timeout",
        target_pid: Optional[int] = None,
        timeout_seconds: Optional[float] = None
    ) -> bool:
        """
        Trigger one snapshot for the current incident.

        Returns:
            True  - Snapshot callback was triggered.
            False - Snapshot was already triggered.
        """

        with self._lock:

            if self._triggered:
                print("[TachyonPulse] Snapshot already triggered.")
                return False

            self._triggered = True

            metadata = {
                "snapshot_id": str(uuid4()),
                "timestamp": datetime.now(
                    timezone.utc
                ).isoformat(),
                "reason": reason,
                "target_pid": target_pid,
                "timeout_seconds": timeout_seconds
            }

            self._last_snapshot = metadata

        print("[TachyonPulse] Hung process detected!")
        print("[TachyonPulse] Triggering snapshot...")

        try:
            self.snapshot_callback(metadata)

        except Exception as error:
            print(
                f"[TachyonPulse] Snapshot callback failed: {error}"
            )
            raise

        print("[TachyonPulse] Snapshot trigger completed.")

        return True

    def on_recovery(self) -> None:
        """
        Reset the trigger after the target recovers.
        A future timeout can then create a new snapshot.
        """

        with self._lock:
            self._triggered = False
            self._last_snapshot = None

        print("[TachyonPulse] Target recovered.")
        print("[TachyonPulse] Snapshot trigger reset.")

    @property
    def is_triggered(self) -> bool:
        with self._lock:
            return self._triggered

    @property
    def last_snapshot(self) -> Optional[dict]:
        with self._lock:
            return (
                self._last_snapshot.copy()
                if self._last_snapshot
                else None
            )
