# ARA 1178 — Apoio de Neurodiversidade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

**Um termômetro para sua rede de apoio — quem cobre o quê.**

Cruze necessidades de apoio com quem pode ajudar: cobertura por área, lacunas a preencher, reservas a confirmar — o termômetro sobe quando a rede sustenta. Privado e offline.

## O que faz

- Cobertura por área a partir da disponibilidade de cada pessoa, ponderada pela urgência
- Lacunas e áreas de uma pessoa só sinalizadas, com o melhor nome indicado
- Termômetro 0-100 para a rede inteira
- {"needs":[{"area":"emotional","urgency":8}],"supports":[{"name":"Ana","availability":8,"areas":["emotional","social"]}]} — area: emotional|practical|work|health|social.

## Demo (offline, dados fictícios, data de referência 2026-12-17)

```console
$ ./bin/ara1178 demo
ARA 1178 — Apoio de Neurodiversidade (demo, 2026-12-17)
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

## Como rodar

```console
./bin/ara1178 serve          # http://127.0.0.1:11780/
./bin/ara1178 demo           # offline demo
./bin/ara1178 support exemplo/rede.json
./bin/ara1178 grafico assets/grafico.svg
./bin/ara1178 --version
make check                  # tests + chart diff + demo + example
```

Abra http://127.0.0.1:PORT/ — inglês por padrão, seletor EN/PT/ES com preferência salva. Language: Python, standard library only, zero dependencies.

## API (só local)

- `GET /api/health` → `{"ok":true,"agente":"ara1178","porta":11780}`
- `GET /api/demo` → demo summary as JSON
- `POST /api/support` → summary for your JSON input

## Testes

```console
make test
```

Os testes cobrem o núcleo, a página trilíngue (mesmas chaves i18n em EN/PT/ES, seletor, localStorage, inglês padrão) e os três READMEs.

## Privacidade

Tudo roda na sua máquina em 127.0.0.1:PORT. Sem conta, sem nuvem, sem telemetria, sem requisições externas; seus dados não saem do aparelho.

## Limites honestos

Limites honestos: organizador local e privado, baseado só no que você registra. Não diagnostica nada e não substitui profissional de saúde, educação ou apoio; em crise ou risco, procure ajuda qualificada ou emergência local.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE). Changes: [CHANGELOG.md](CHANGELOG.md).
