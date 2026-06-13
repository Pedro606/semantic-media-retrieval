import json

from pathlib import Path


class HistoryRepository:

    def __init__(
        self,
        history_file
    ):

        self.history_file = (
            Path(history_file)
        )

    def load(self):

        if not self.history_file.exists():

            return set()

        return set(
            json.loads(
                self.history_file.read_text(
                    encoding="utf-8"
                )
            )
        )

    def save(
        self,
        ids
    ):

        self.history_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.history_file.write_text(
            json.dumps(
                list(ids),
                indent=2
            ),
            encoding="utf-8"
        )