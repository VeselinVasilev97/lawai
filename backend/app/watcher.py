import logging
from pathlib import Path

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

from app.config import settings

logger = logging.getLogger(__name__)

_SUPPORTED = {".pdf", ".txt"}

_observer: Observer | None = None


class _Handler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        path = Path(event.src_path)
        if path.suffix.lower() not in _SUPPORTED:
            return
        logger.info("New file detected: %s", path.name)
        try:
            from app.ingest.pipeline import ingest_file
            count = ingest_file(str(path))
            logger.info("Ingested %s → %d chunks", path.name, count)
        except Exception:
            logger.exception("Failed to ingest %s", path.name)


def start_watcher() -> None:
    global _observer
    watch_dir = Path(settings.knowledge_base_dir)
    watch_dir.mkdir(parents=True, exist_ok=True)

    _observer = Observer()
    _observer.schedule(_Handler(), str(watch_dir), recursive=False)
    _observer.start()
    logger.info("File watcher started — watching %s", watch_dir.resolve())


def stop_watcher() -> None:
    global _observer
    if _observer:
        _observer.stop()
        _observer.join()
        logger.info("File watcher stopped")


def watcher_status() -> str:
    return "running" if (_observer and _observer.is_alive()) else "stopped"
