# ArKeyboard 2.0 branch setup

This branch is isolated from `main`. GitHub Actions will extract the original project archive and publish the extracted source as the `ArKeyboard-source-v2.0` artifact for inspection before code changes.

Build workflow remains on the known-good extraction and APK build path while the source changes are reviewed and re-applied safely.
