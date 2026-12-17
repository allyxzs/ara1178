# ARA 1178 — Apoyo a la Neurodiversidad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

**Un termómetro para tu red de apoyo: quién cubre qué.**

Cruza necesidades de apoyo con quién puede ayudar: cobertura por área, huecos que llenar, respaldos que confirmar; el termómetro sube cuando la red sostiene. Privado y sin conexión.

## Qué hace

- Cobertura por área desde la disponibilidad de cada persona, ponderada por urgencia
- Huecos y áreas de una sola persona señalados, con el mejor nombre
- Termómetro 0-100 para toda la red
- {"needs":[{"area":"emotional","urgency":8}],"supports":[{"name":"Ana","availability":8,"areas":["emotional","social"]}]} — area: emotional|practical|work|health|social.

## Demo (sin conexión, datos ficticios, fecha de referencia 2026-12-17)

```console
$ ./bin/ara1178 demo
ARA 1178 — Apoyo a la Neurodiversidad (demo, 2026-12-17)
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

## Cómo ejecutar

```console
./bin/ara1178 serve          # http://127.0.0.1:11780/
./bin/ara1178 demo           # offline demo
./bin/ara1178 support exemplo/rede.json
./bin/ara1178 grafico assets/grafico.svg
./bin/ara1178 --version
make check                  # tests + chart diff + demo + example
```

Abre http://127.0.0.1:PORT/ — inglés por defecto, selector EN/PT/ES con preferencia guardada. Language: Python, standard library only, zero dependencies.

## API (solo local)

- `GET /api/health` → `{"ok":true,"agente":"ara1178","porta":11780}`
- `GET /api/demo` → demo summary as JSON
- `POST /api/support` → summary for your JSON input

## Pruebas

```console
make test
```

Las pruebas cubren el núcleo, la página trilingüe (mismas claves i18n en EN/PT/ES, selector, localStorage, inglés por defecto) y los tres README.

## Privacidad

Todo corre en tu máquina en 127.0.0.1:PORT. Sin cuenta, sin nube, sin telemetría, sin peticiones externas; tus datos no salen del dispositivo.

## Límites honestos

Límites honestos: organizador local y privado, basado solo en lo que registras. No diagnostica nada y no sustituye a un profesional de salud, educación o apoyo; en crisis o riesgo, busca ayuda cualificada o emergencias locales.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE). Changes: [CHANGELOG.md](CHANGELOG.md).
