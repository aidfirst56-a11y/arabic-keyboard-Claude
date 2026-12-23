# ArKeyboard 2.0 branch setup

This branch is isolated from `main`. GitHub Actions extracts the original project archive, applies verified source edits, uploads the resulting source artifact for inspection, and builds a debug APK.

## First verified change batch

- Replaced the three-dot strip control with a monochrome gear at the far left.
- Kept the emoji control at the far right and forces text presentation for its monochrome symbol.
- Multi-line text fields now show and insert a newline; action keys remain available for single-line fields.
- Simplified the dark theme label to `داكن` and the standard Arabic layout label to `قياسي`.
- Strengthened the selected-state outline for theme and layout cards.

The first source patch and APK build passed on GitHub Actions. Further work will be staged in small, separately verified batches.