# MorseCraft

Encode and decode International Morse code, or generate a standards-timed WAV tone track using only Python's standard library.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/runtime-standard%20library-16A34A) ![License](https://img.shields.io/badge/license-MIT-8B5CF6)

<img src="assets/flow.svg" alt="MorseCraft animated workflow" width="100%">

## What it does

- Text-to-Morse and Morse-to-text conversion
- International letters, digits and common punctuation
- Generate mono WAV tone tracks with configurable speed and pitch
- Reject unsupported symbols and invalid timing settings
- No third-party packages

## Run

Python 3.10 or newer is recommended. There are no third-party dependencies.

```bash
python3 main.py --help
python3 main.py encode "SOS HELP"
python3 main.py decode "... --- ..."
python3 main.py wav "SOS" --out sos.wav --wpm 15
```

## Test

```bash
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

## Project layout

- `main.py` — command-line application and self-test
- `tests/test_cli.py` — CLI regression test
- `.github/workflows/test.yml` — automated test workflow
- `assets/flow.svg` — animated README graphic

## Notes

The generated WAV is a simple practice tone, not a radio transmitter or communications device. Unsupported characters are rejected rather than silently discarded.

## Contributing

Open an issue with a reproducible example. Keep the tool dependency-free and add regression coverage for fixes.

## License

MIT — see [LICENSE](LICENSE).
