# Dish photos

Add a photo here using the exact menu item ID from `menu.json` as its filename:

```text
12-10-quattro-formaggi.webp
```

WebP is recommended to keep downloads fast. JPEG (`.jpg`, `.jpeg`) and PNG (`.png`) are also supported. After adding or replacing photos, regenerate `menu.json`:

```sh
python3 scripts/build-menu.py
```

To upload through GitHub, open this folder, choose **Add file → Upload files**, select the photos, and commit. The filename still needs to match the item's ID.

The generator connects each image to the menu item with the matching ID. A small set of existing photos with different filenames are connected through explicit aliases in `scripts/build-menu.py`; aliases may connect one photo to multiple menu items with the same name. Filenames that do not match an item ID or a configured alias, duplicate images for one dish, and unsupported file types are reported as errors.

If a photo is for a dish that is not yet listed in the menu, place it in `pending/`. Pending photos are not connected to menu items.
