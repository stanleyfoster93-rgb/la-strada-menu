import json
import runpy
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MENU = runpy.run_path(str(ROOT / "scripts" / "build-menu.py"))


class MenuTranslationTests(unittest.TestCase):
    def test_phrase_translation_preserves_meaning_and_grammar(self):
        source = "Ceapă roșie, sfeclă roșie, vișină înghețată, unt de cacao."
        self.assertEqual(
            MENU["translate_description"](source, "ru"),
            "Красный лук, свёкла, замороженная вишня, масло какао.",
        )
        self.assertEqual(
            MENU["translate_description"](source, "en"),
            "Red onion, beetroot, frozen sour cherries, cocoa butter.",
        )

    def test_names_and_brand_words(self):
        translate = MENU["translate_name"]
        self.assertEqual(translate("Caesar cu pui", "ru"), "«Цезарь» с курицей")
        self.assertEqual(translate("Beermaster Brewery — Golden Lager", "en"), "Beermaster Brewery — Golden Lager")
        self.assertEqual(translate("Captain Morgan Spiced Gold", "ru"), "Captain Morgan Spiced Gold")
        self.assertEqual(translate("Gold", "ru"), "Золотая текила")

    def test_retropina_pane_names(self):
        data = json.loads((ROOT / "menu.json").read_text(encoding="utf-8"))
        items = {item["id"]: item for category in data["categories"] for item in category["items"]}
        item = items["20-19-retropina-pane"]
        self.assertEqual(item["name"], {
            "ro": "Retropina Pane",
            "en": "Fried Smelt",
            "ru": "Корюшка Фри",
        })
        self.assertNotIn("badge", item)

    def test_frozen_fruit_and_cocoa_butter_are_not_milk(self):
        infer = MENU["infer_allergens"]
        self.assertEqual(infer("Vișină înghețată, unt de cacao."), MENU["ALLERGEN_STATUS"]["none"])
        self.assertEqual(infer("Unt de cacao, grăsime lactată.")["ru"], ["Молоко"])

    def test_dish_photos_are_present_in_generated_menu(self):
        data = json.loads((ROOT / "menu.json").read_text(encoding="utf-8"))
        items = {item["id"]: item for category in data["categories"] for item in category["items"]}
        for item_id, image in {
            "3-7-soleanca": "assets/images/3-7-soleanca.webp",
            "9-1-tocana-de-porc-cu-mamaliga": "assets/images/9-1-tocana-de-porc-cu-mamaliga.webp",
            "12-10-quattro-formaggi": "assets/images/12-10-quattro-formaggi.webp",
            "4-11-cu-pui-in-sos-de-frisca": "assets/images/4-11-cu-pui-in-sos-de-frisca.webp",
            "14-3-cheesecake": "assets/images/14-3-cheesecake.webp",
            "14-6-desert-cusma-lui-guguta": "assets/images/14-6-desert-cusma-lui-guguta.webp",
            "14-8-clatite-cu-branza-si-stafide": "assets/images/14-8-clatite-cu-branza-si-stafide.webp",
            "1-1-gustare-haiduc": "assets/images/1-1-gustare-haiduc.webp",
            "10-1-piure-de-cartofi": "assets/images/10-1-piure-de-cartofi.webp",
            "4-7-vita-si-porc": "assets/images/4-7-vita-si-porc.webp",
            "4-8-branza": "assets/images/4-7-vita-si-porc.webp",
            "4-9-cartofi": "assets/images/4-7-vita-si-porc.webp",
            "3-1-zeama": "assets/images/3-1-zeama.webp",
            "3-2-supa-crema-de-pui-cu-ciuperci": "assets/images/3-2-supa-crema-de-pui-cu-ciuperci.webp",
            "3-3-supa-crema-cu-cartof-si-ciuperci": "assets/images/3-3-supa-crema-cu-cartof-si-ciuperci.webp",
            "3-4-supa-cu-perisoare": "assets/images/3-4-supa-cu-perisoare.webp",
            "3-5-bors-cu-carne-de-porc": "assets/images/3-5-bors-cu-carne-de-porc.webp",
            "3-6-bors-cu-fasole": "assets/images/3-6-bors-cu-fasole.webp",
            "3-8-supa-de-mazare-cu-bacon": "assets/images/3-8-supa-de-mazare-cu-bacon.webp",
            "3-9-supa-de-mazare": "assets/images/3-9-supa-de-mazare.webp",
            "7-5-tocana-de-pui-cu-mamaliga": "assets/images/7-5-tocana-de-pui-cu-mamaliga.webp",
            "8-2-tocana-de-vita-cu-mamaliga": "assets/images/8-2-tocana-de-vita-cu-mamaliga.webp",
            "13-1-vegetarian": "assets/images/13-1-vegetarian.webp",
            "13-2-cu-carne-de-vita": "assets/images/13-2-cu-carne-de-vita.webp",
            "13-3-cu-carne-de-pui": "assets/images/13-3-cu-carne-de-pui.webp",
            "13-4-cheese-burger-cu-carne-de-pui": "assets/images/13-4-cheese-burger-cu-carne-de-pui.webp",
            "13-5-cheese-burger-cu-carne-de-vita": "assets/images/13-5-cheese-burger-cu-carne-de-vita.webp",
            "2-7-vitamin": "assets/images/2-7-vitamin.webp",
            "2-4-caesar-cu-pui": "assets/images/2-4-caesar-cu-pui.webp",
            "15-1-ketchup": "assets/images/кетчуп.webp",
            "15-2-maioneza": "assets/images/майонез.webp",
            "15-3-sos-tartar": "assets/images/тартар.webp",
            "15-4-mustar": "assets/images/горчица.webp",
            "6-4-tigaie-cu-cartofi-carne-si-ou": "assets/images/6-4-tigaie-cu-cartofi-carne-si-ou.webp",
            "11-3-spaghetti-carbonara": "assets/images/11-3-spaghetti-carbonara.webp",
            "9-2-steak-din-ceafa-de-porc": "assets/images/9-2-steak-din-ceafa-de-porc.webp",
            "9-3-costita-la-grill-cu-mujdei": "assets/images/9-3-costita-la-grill-cu-mujdei.webp",
            "20-15-sudjuk": "assets/images/20-15-sudjuk.webp",
            "10-4-mamaliga-cu-branza": "assets/images/10-4-mamaliga-cu-branza.webp",
            "10-8-legume-la-gratar": "assets/images/10-8-legume-la-gratar.webp",
            "2-9-salata-rustica-cu-couscous": "assets/images/2-9-salata-rustica-cu-couscous.webp",
            "7-1-kebab-mix-plate": "assets/images/7-1-kebab-mix-plate.webp",
            "17-1-mojito": "assets/images/Mojito.webp",
            "19-2-mojito": "assets/images/Mojito.webp",
            "17-2-sangria": "assets/images/Sangria.webp",
            "19-3-sangria": "assets/images/Sangria.webp",
            "17-4-ice-tea": "assets/images/Ice Tea.webp",
            "17-5-fruit-limonada": "assets/images/Lemonada.webp",
            "17-7-cream-soda": "assets/images/Cream Soda.webp",
            "17-9-pure-passion": "assets/images/Pure Passion.webp",
            "17-10-bumblebee": "assets/images/Bumble Bee.webp",
            "19-1-aperol-spritz": "assets/images/Aperol Spritz.webp",
            "19-5-cuba-libre": "assets/images/Cuba Libre.webp",
            "19-9-paradise": "assets/images/Paradise.webp",
            "19-12-sweet-hugo": "assets/images/Sweet Hugo.webp",
            "19-14-long-island-ice-tea": "assets/images/Long Island Iced Tea.webp",
            "19-16-martini-fiero-tonic": "assets/images/Martini Fiero Tonic.webp",
            "19-17-cosmopolitan": "assets/images/Cosmopolitan.webp",
        }.items():
            with self.subTest(item_id=item_id):
                self.assertEqual(items[item_id]["image"], image)
                self.assertTrue((ROOT / image).is_file())
        self.assertTrue((ROOT / "assets/images/pending/koryushka.webp").is_file())
        self.assertTrue((ROOT / "assets/images/pending/Картофель с пармезаном.webp").is_file())

    def test_image_discovery_uses_item_id_as_filename(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory) / "assets" / "images"
            directory.mkdir(parents=True)
            (directory / "3-7-soleanca.jpg").touch()
            items = [{"id": "3-7-soleanca"}]

            MENU["attach_images"](items, directory, Path(temporary_directory))

            self.assertEqual(items[0]["image"], "assets/images/3-7-soleanca.jpg")

    def test_image_discovery_supports_aliases_for_multiple_items(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory) / "assets" / "images"
            directory.mkdir(parents=True)
            (directory / "Mojito.webp").touch()
            items = [{"id": "17-1-mojito"}, {"id": "19-2-mojito"}]

            MENU["attach_images"](items, directory, Path(temporary_directory))

            self.assertEqual(items[0]["image"], "assets/images/Mojito.webp")
            self.assertEqual(items[1]["image"], "assets/images/Mojito.webp")

    def test_image_discovery_rejects_unknown_item_ids(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            (directory / "not-a-menu-item.webp").touch()

            with self.assertRaisesRegex(ValueError, "must match a menu item ID"):
                MENU["attach_images"]([{"id": "3-7-soleanca"}], directory, Path(temporary_directory))

    def test_image_discovery_rejects_duplicate_images(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            (directory / "3-7-soleanca.webp").touch()
            (directory / "3-7-soleanca.png").touch()

            with self.assertRaisesRegex(ValueError, "Multiple images"):
                MENU["attach_images"]([{"id": "3-7-soleanca"}], directory, Path(temporary_directory))

    def test_image_discovery_ignores_pending_subdirectory(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory) / "assets" / "images"
            pending = directory / "pending"
            pending.mkdir(parents=True)
            (pending / "koryushka.webp").touch()
            items = [{"id": "3-7-soleanca"}]

            MENU["attach_images"](items, directory, Path(temporary_directory))

            self.assertNotIn("image", items[0])

    def test_tocana_names_in_generated_menu(self):
        data = json.loads((ROOT / "menu.json").read_text(encoding="utf-8"))
        items = {item["id"]: item for category in data["categories"] for item in category["items"]}
        for item_id, name in {
            "7-5-tocana-de-pui-cu-mamaliga": "Токана из курицы с мамалыгой",
            "8-2-tocana-de-vita-cu-mamaliga": "Токана из говядины с мамалыгой",
            "9-1-tocana-de-porc-cu-mamaliga": "Токана из свинины с мамалыгой",
        }.items():
            with self.subTest(item_id=item_id):
                self.assertEqual(items[item_id]["name"]["ru"], name)
        self.assertEqual(items["3-13-scrob-cu-branza"]["name"]["ru"], "Скроб с брынзой")
        self.assertEqual(items["9-3-costita-la-grill-cu-mujdei"]["name"]["ru"], "Костица с соусом «Муждей»")
        self.assertEqual(items["10-4-mamaliga-cu-branza"]["name"]["ru"], "Мамалыга с брынзой")

    def test_pie_names_in_russian_menu(self):
        data = json.loads((ROOT / "menu.json").read_text(encoding="utf-8"))
        items = {item["id"]: item for category in data["categories"] for item in category["items"]}
        expected_names = {
            "4-1-placinta-cu-branza-de-vaci-si-verdeata": "С творогом и зеленью",
            "4-2-cascaval": "С сыром",
            "4-3-cartofi": "С картофелем",
            "4-4-varza": "С капустой",
            "4-5-visina": "С вишней",
            "4-6-mar-bostan": "С яблоком / тыквой",
        }
        for item_id, name in expected_names.items():
            with self.subTest(item_id=item_id):
                self.assertEqual(items[item_id]["name"]["ru"], name)

    def test_generated_data_includes_corrected_text(self):
        data = json.loads((ROOT / "menu.json").read_text(encoding="utf-8"))
        items = {item["id"]: item for category in data["categories"] for item in category["items"]}
        self.assertEqual(len(items), 247)
        salad = items["2-3-din-legume"]
        self.assertIn("красный лук", salad["description"]["ru"])
        self.assertEqual(salad["name"]["ru"], "Овощной салат")
        pie = items["4-5-visina"]
        self.assertEqual(pie["allergens"], MENU["ALLERGEN_STATUS"]["none"])
        self.assertIn("păstăi", items["10-7-cartof-cu-ciuperci-pastari"]["name"]["ro"])
        cheese_pie = items["4-1-placinta-cu-branza-de-vaci-si-verdeata"]
        self.assertEqual(cheese_pie["name"]["ro"], "Plăcintă cu brânză de vaci și verdeață")
        self.assertEqual(cheese_pie["name"]["en"], "Pie with cottage cheese and herbs")
        self.assertEqual(cheese_pie["name"]["ru"], "С творогом и зеленью")
        self.assertIn("cottage cheese", cheese_pie["description"]["en"].casefold())
        self.assertIn("творог", cheese_pie["description"]["ru"].casefold())


if __name__ == "__main__":
    unittest.main()
