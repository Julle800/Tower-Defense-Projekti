import sqlite3
from pathlib import Path

KANSIO = Path(__file__).resolve().parent.parent / "Tietokanta"
DB_POLKU = KANSIO / "pelitulokset.db"
SQL_POLKU = KANSIO / "Tietokanta.sql"


class Tietokanta:
    def __init__(self):
        self.yhteys = sqlite3.connect(DB_POLKU)
        # Luodaan taulut Tietokanta.sql:n perusteella jos niitä ei vielä ole
        with open(SQL_POLKU, encoding="utf-8") as f:
            self.yhteys.executescript(f.read())

    def tallenna_tulos(self, pisteet, aika):
        self.yhteys.execute(
            "INSERT INTO pelit (pisteet, aika_sekuntia) VALUES (?, ?)",
            (pisteet, aika),
        )
        self.yhteys.commit()

    def paras_pisteet(self):
        tulos = self.yhteys.execute("SELECT MAX(pisteet) FROM pelit").fetchone()[0]
        return tulos or 0

    def paras_aika(self):
        tulos = self.yhteys.execute("SELECT MAX(aika_sekuntia) FROM pelit").fetchone()[0]
        return tulos or 0

    def top_tulokset(self, määrä=5):
        return self.yhteys.execute(
            "SELECT pisteet, aika_sekuntia, pvm FROM pelit "
            "ORDER BY pisteet DESC, aika_sekuntia DESC LIMIT ?",
            (määrä,),
        ).fetchall()

    def sulje(self):
        self.yhteys.close()