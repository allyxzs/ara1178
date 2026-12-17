# ARA 1178 — Neurodiversity Support

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

**A thermometer for your support network — who covers what.**

Map support needs against the people who can help: coverage per area, gaps to fill, backups to confirm — the thermometer rises as the network holds. Private and offline.

## What it does

- Coverage per need area from each supporter's availability, weighted by urgency
- Gaps and single-person areas flagged, with the best person named
- Thermometer score 0-100 for the whole network
- {"needs":[{"area":"emotional","urgency":8}],"supports":[{"name":"Ana","availability":8,"areas":["emotional","social"]}]} — area: emotional|practical|work|health|social.

## Demo (offline, fictional data, reference date 2026-12-17)

```console
$ ./bin/ara1178 demo
ARA 1178 — Neurodiversity Support (demo, 2026-12-17)
- health      urgency 9  coverage  70%  covered  Carla · 1 people
- emotional   urgency 8  coverage  80%  covered  Ana · 2 people
- work        urgency 7  coverage  60%  covered  Bruno · 2 people
- practical   urgency 6  coverage  60%  covered  Bruno · 1 people
- social      urgency 5  coverage  80%  covered  Ana · 2 people
coverage 70% (partial) · 5/5 needs covered · 0 gaps · 4 supporters · tips: confirm_backup, thank_network, review_plan
Note: it does not diagnose; it only maps the support you describe.
```

![print](assets/print.png)

![chart](assets/grafico.svg)

## Run

```console
./bin/ara1178 serve          # http://127.0.0.1:11780/
./bin/ara1178 demo           # offline demo
./bin/ara1178 support exemplo/rede.json
./bin/ara1178 grafico assets/grafico.svg
./bin/ara1178 --version
make check                  # tests + chart diff + demo + example
```

Open http://127.0.0.1:PORT/ — English by default, EN/PT/ES selector with saved preference. Language: Python, standard library only, zero dependencies.

## API (local only)

- `GET /api/health` → `{"ok":true,"agente":"ara1178","porta":11780}`
- `GET /api/demo` → demo summary as JSON
- `POST /api/support` → summary for your JSON input

## Tests

```console
make test
```

Tests cover the core, the trilingual page (same i18n keys in EN/PT/ES, selector, localStorage, English default) and the three READMEs.

## Privacy

Everything runs on your machine at 127.0.0.1:PORT. No account, no cloud, no telemetry, no external requests; your data never leaves the device.

## Honest limits

Honest limits: a local, private organizer based only on what you write down. It does not diagnose anything and does not replace a health, education or support professional; if you are in crisis or at risk, seek qualified help or local emergency services.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE). Changes: [CHANGELOG.md](CHANGELOG.md).
