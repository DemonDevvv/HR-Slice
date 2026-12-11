# HR-Slice Engine

**HR-Slice** is an independent fork of [P-Slice](https://github.com/Psych-Slice/P-Slice), a Friday Night Funkin' engine that combines Psych Engine workflows with features and presentation from newer FNF versions.

This fork keeps the upstream engine and its existing systems as the foundation while providing a separate place for HR-Slice-specific improvements.

## Current foundation

- V-Slice-inspired Freeplay menu and results screen.
- Character selector and player editor.
- Pausable cutscenes and the existing P-Slice gameplay/options systems.
- Psych Lua/HScript mod support where supported by the build target.
- Original P-Slice content, assets and engine functionality.

## Building

HR-Slice currently targets **Windows desktop builds** through GitHub Actions.

1. Open the [Actions tab](https://github.com/DemonDevvv/HR-Slice/actions).
2. Select **HR-Slice Windows Build**.
3. Open the latest successful run.
4. Download the `HR-Slice-Windows` artifact.

The Windows workflow runs automatically when commits are pushed to `master` or `master-dev`. It can also be started manually with **Run workflow**.

For local compilation, use the upstream P-Slice setup instructions as a starting point. The project requires Haxe 4.3.6 or newer and the native Windows build toolchain described by P-Slice.

## Upstream, credits and license

HR-Slice is a fork; it is not the original P-Slice project.

- Upstream project: [Psych-Slice/P-Slice](https://github.com/Psych-Slice/P-Slice)
- Upstream wiki: [P-Slice Wiki](https://github.com/Psych-Slice/P-Slice/wiki)
- Original contributors: [P-Slice contributors](https://github.com/Psych-Slice/P-Slice/graphs/contributors)

The upstream project and its contributors retain their respective credits. HR-Slice preserves the upstream [Apache License 2.0](LICENSE). Changes made specifically for HR-Slice will be documented in this repository.

## Development

- `master`: stable HR-Slice development branch.
- `master-dev`: optional development branch for work in progress.

Please keep changes focused and test Windows builds before considering a change stable.
