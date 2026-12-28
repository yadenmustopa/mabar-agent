---
name: product
description: Save, find and reuse product data and product photos stored in Mabar. Use before generating anything that shows a product.
---
# Products

Commands (check `mabar-agent product-reference <command> --help` first):

```sh
mabar-agent --json product-reference list
mabar-agent --json product-reference inspect <id>
mabar-agent --json product-reference photos <id>
mabar-agent --json product-reference create --request-file product.json
```

`create` and `update` take a request file with the product data, one main photo (`primary`) and optionally the multi-view sheet (`body`). `--dry-run` shows the plan first. Ask the user before `delete`; it cannot be undone.

Product photos are stored once. Never ask the user again for a photo Mabar already has: `mabar-agent --json product-reference photos <id>` saves them as local files (main photo and multi-view sheet) to use as references. The generation prompt is written at generation time; it is not stored on the product.

Product data: never assume a product's size (`dimension`). Fill it only from what the user says or from a source you can show (label, packaging, official product page), and tell the user which. Do not estimate it from a photo, a category or a similar product. If there is no such source, leave it empty and ask.

Uploading a local file: Mabar only reads from its own folders, listed by `mabar-agent --json schema` (`data.workspace_roots`). Copy a file from elsewhere into a subfolder of the user's result folder (not the app data folder) and upload the copy; `PATH_OUTSIDE_WORKSPACE` means it is still outside. If no result folder is listed, ask the user to choose one in Mabar.
