import json
from pathlib import Path

from moly_hu.moly_hu import Book

SCRIPT_DIR = Path(__file__).parent
BOOKS_JSON_DIR = SCRIPT_DIR / "books"


def test_raymond_feist_erzoszivu_magus():
    d = json.loads(
        Path(BOOKS_JSON_DIR / "raymond-feist-erzoszivu-magus.json").read_text()
    )
    book = Book(d[0])

    assert book.authors() == ["Raymond E. Feist"]
    assert book.title() == "Az érzőszívű mágus"
    assert book.series() == "A Résháború"
    assert book.series_index() == 1
    assert book.publisher() == "Unikornis"
    assert book.publication_date() == 1991
    assert book.isbn() == "9637519416"
    assert book.cover_urls() == [
        "https://assets.moly.hu/system/covers/big/covers_4959.jpg"
    ]
    assert book.rating() == 4.64
    assert book.languages() == ["hu"]

    expected_tags = [
        "amerikai szerző",
        "elf",
        "fantasy",
        "felnőtté válás",
        "háború",
        "heroikus fantasy",
        "high fantasy",
        "ifjúsági",
        "kaland",
        "mágia",
        "magyar nyelvű",
        "portál fantasy",
        "rabszolgaság",
        "regény",
        "sárkány",
        "sorozat része",
        "testvérek",
        "varázsló",
    ]
    assert book.tags() == expected_tags

    expected_description = "Pug, a varázsló inasa megmenti Carline hercegnőt a koboldoktól, ezért nemesi rangot kap... Barátját, Tomast, az utolsó aranysárkány gyönyörű aranykarddal és vérttel ajándékozza meg. A Királyságot több oldalról fenyegeti veszély: a harcias tsuranik és a Fekete Testvériség kegyetlen harcosai megpróbálják elfoglalni a földet, amelyet emberek, tündérek, törpék együtt védelmeznek. Pug egy Résen át másik térdimenzióba kerül, új személyiséget kap, de mágikus képességeivel felülkerekedik az elnyomó Nagy Emberek praktikáin..."
    assert book.description() == expected_description
