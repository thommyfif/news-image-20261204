// Entry program for news-image-20261204: copy the front page to /output.
// The image is drawn in advance by render.py (Pillow, flat vector art);
// this program only places the finished PNG where the grader reads it.
import { chmodSync, copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const target = join(outDir, "entry.png");
copyFileSync(new URL("./entry.png", import.meta.url), target);
chmodSync(target, 0o644);
