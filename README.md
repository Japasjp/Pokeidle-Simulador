# Laboratório de Hunts

Simulador de hunts do PokeIdle. Versão atual: veja o `CHANGELOG.md`.

O app é um único arquivo HTML, gerado por `python3 build.py` (cria `standalone.html`).
No GitHub, a ação "Publicar app" faz isso a cada envio e publica o site no GitHub Pages.

## Arquivos

- `page.html`: interface
- `engine.js`: motor da simulação
- `config.js`: configuração padrão
- `dex.json`: Pokédex
- `torre.json`: dados da Torre Eterna
- `mapas/` e `mapas-do-jogo.json`: mapas das hunts
- `hunts.txt`: liga cada pokémon a mapa, início e spawns
- `precos-pedras.txt`: preços das pedras de evolução
- `CHANGELOG.md`: histórico de versões

## Site no GitHub Pages

Em Settings > Pages, escolha **GitHub Actions** como fonte.
