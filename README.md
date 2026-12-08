# Brew tap for Clever Cloud tools

This tap installs Clever Cloud tools on macOS.

## Install

- `brew install CleverCloud/homebrew-tap/clever-tools`
- `brew install CleverCloud/homebrew-tap/etiage`

etiage is the disk-space watchdog for a Mac that runs code harnesses. It measures, warns, and never deletes. Apple Silicon only. After install, run `etiage installer` once.

`Formula/etiage.rb` follows the latest GitHub release of [CleverCloud/etiage](https://github.com/CleverCloud/etiage). The workflow `aligner-etiage` does that on a schedule, or on demand.