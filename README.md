<div align="center">

![Mainuan otimizador Icon](/src/logo.png)

# MAINUAN OTIMIZADOR

Gestor gráfico dos serviços do **systemd** para Ubuntu, Kubuntu e Debian: controle serviços e
temporizadores, leia os registos do sistema, veja o que atrasa o arranque, diagnostique e repare
o que está avariado e desfaça qualquer alteração a partir do histórico.

![Versão](https://img.shields.io/badge/versão-3.0.0-0fb5c4)
![Licença](https://img.shields.io/badge/licença-GPL--3.0--or--later-blue)
![Plataforma](https://img.shields.io/badge/plataforma-Linux-lightgrey)

![Resumo](screenshots/screenshot01.png)

</div>

## Funcionalidades

| Página | O que faz |
|---|---|
| **Resumo** | Serviços ativos, inativos e falhados, saúde do sistema, tempo de arranque, próximos temporizadores, serviços que mais memória usam, erros das últimas 24 h e dados do sistema. |
| **Serviços** | Todos os serviços do sistema e do utilizador, com estado, arranque e memória. Iniciar, parar, reiniciar, ativar e desativar; detalhes e `systemctl status`. Os serviços essenciais estão protegidos. |
| **Temporizadores** | As tarefas agendadas: serviço que executam, próxima e última execução, frequência e interruptor para ativar ou desativar. |
| **Registos** | O diário de todo o sistema ou de um serviço, com filtros de gravidade, período e texto, modo em direto e exportação. |
| **Diagnóstico** | Agrupa os erros, explica cada um e repara o que tem reparação (reinstalar pacote, `dpkg --configure -a`, `apt-get -f install`, reiniciar ou desativar unidades, remover ligações quebradas). |
| **Otimização** | Sugestões para desligar serviços de que o computador não precisa (impressão sem impressora, Bluetooth sem adaptador…), com a memória e o tempo de arranque que se ganham. |
| **Análise de arranque** | Duração do arranque por fases, gráfico dos últimos arranques, unidades mais lentas, temporizadores frequentes e cadeia crítica. |
| **Histórico** | Todas as alterações feitas na aplicação, com o botão **Desfazer**. |
| **Acerca** | Versão, autor, licença e atalhos de teclado. |

Outras características:

- Menu lateral por secções (Gerir, Desempenho, Atividade), recolhível só com ícones.
- Tema claro ou escuro automático, conforme o sistema.
- Idioma automático, conforme o sistema: português (Portugal), português (Brasil), inglês, espanhol e francês.
- Todas as ações de administração passam por um único helper validado (polkit/`pkexec`), sem shell; uma só palavra-passe por lote.
- Atalhos: **F1** Acerca · **F5** Atualizar · **Ctrl+I** Mais informações · **Ctrl+Tab** / **Ctrl+Shift+Tab** página seguinte / anterior · **Ctrl+Q** Sair.

## Capturas de ecrã

| | |
|---|---|
| ![Serviços](screenshots/screenshot02.png) | ![Temporizadores](screenshots/screenshot03.png) |
| ![Registos](screenshots/screenshot04.png) | ![Diagnóstico](screenshots/screenshot05.png) |
| ![Otimização](screenshots/screenshot06.png) | ![Análise de arranque](screenshots/screenshot07.png) |
| ![Histórico](screenshots/screenshot08.png) | ![Tema claro](screenshots/screenshot09-tema-claro.png) |

## Instalação

Descarregue o ficheiro `.deb` da página **Releases** e instale-o:

```bash
sudo apt install ./mainuan-otimizador_3.0.0_all.deb
```
## Remover
 
```bash
sudo apt remove mainuan-otimizador
```
Também pode abri-lo diretamente na Mainuan Store ou noutro centro de software.

**Requisitos:** 
Python 3.10 ou superior, PySide6 (ou PyQt5), systemd, polkit (`pkexec`), apt e dpkg.

Ao atualizar a partir da 2.x, a antiga gestão de memória (swap, zram e zswap) é removida
automaticamente, incluindo o seu serviço de arranque e a configuração em `/etc/mainuan-otimizador`.

## Estrutura do projeto

```
mainuan-otimizador/
├── src/                 código Python da aplicação
│   ├── app.py           janela principal, tema, menu, Acerca e atalhos
│   ├── syspages.py      páginas (Resumo, Serviços, Temporizadores, Registos, …)
│   ├── sysmgr.py        leitura do systemd, diário, diagnóstico, otimização e histórico
│   ├── helper.py        helper com privilégios (pkexec), com validação de tudo o que recebe
│   ├── core.py          chamada ao helper e deteção do tema
│   ├── common.py        nome, versão e funções partilhadas
│   ├── i18n.py          deteção automática do idioma
│   ├── translations.py  traduções (en, es, fr, pt-BR)
│   └── logo.png
├── data/                atalho .desktop, política polkit, AppStream, ícones e página de manual
├── debian/              control, postinst, postrm e copyright do pacote
├── screenshots/         capturas de ecrã
├── release/             pacote .deb e notas da versão
├── build-deb.sh         script de construção do pacote
├── CHANGELOG.md
├── LICENSE
└── README.md
```
## Licença

Distribuído sob a licença **GPL-3.0 ou posterior**. Vê o ficheiro [LICENSE](LICENSE).

## Autor

**David Caixinha** — tugatechlaDC

## License

GPL-3.0 - See [LICENSE](LICENSE)

## Contribuição

Report issues in [Issues](https://github.com/mainuan/mainuan-otimizador/issues)
and submit changes via pull request to the `main` branch. Every PR must pass the
[CI](https://github.com/mainuan/mainuan-otimizador/actions/workflows/ci.yml)
checks, which must all be green (passing). Document any visible changes in
[CHANGELOG.md](CHANGELOG.md) and `debian/changelog`.

