# Changelog

Todas as alterações relevantes do MAINUAN OTIMIZADOR ficam registadas neste ficheiro.

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-PT/1.1.0/).

## [3.0.0] - 2026-12-16

Nova versão principal: a aplicação passa a ser um gestor completo dos serviços do systemd,
organizado em oito páginas. Mantém as cores, o visual, o menu lateral, o menu Acerca e a
deteção automática do idioma das versões anteriores.

### Adicionado

- **Temporizadores**: nova página com todas as tarefas agendadas do sistema, o serviço que
  cada uma executa, a próxima e a última execução, a frequência e um interruptor para ativar
  ou desativar (agora e no arranque). Pesquisa e ordenação por coluna.
- **Registos**: nova página para ler o diário de todo o sistema ou de um serviço, com
  sugestões de nomes de serviços, filtros de gravidade (Emergência, Erro, Aviso+, Info,
  Depuração), período (esta sessão, 24 h, 7 d) e texto, modo «Seguir em direto», exportação
  para ficheiro e contagem de linhas, erros e avisos.
- **Resumo**: novos cartões «Temporizadores» (número e próximas execuções) e «Erros do sistema
  · 24 h» (total e origens com mais erros); cartão «Sistema» com CPU e memória em uso.
- **Serviços**: cartões com o total de serviços, ativos, falhados e protegidos; filtros em
  botões (Todos / Ativos / Falhados / Inativos e Todos / Sistema / Utilizador).
- **Otimização**: cartão «Candidatos» e barra de seleção fixa no fundo da página.
- **Análise de arranque**: cartões Total, Kernel, Initrd e Sistema; gráfico dos últimos
  arranques com média, melhor e pior; unidades mais lentas e temporizadores frequentes lado a lado.
- Cabeçalho fixo em todas as páginas, com ícone, título, descrição, «Mais informações» e «Atualizar».
- Menu lateral organizado por secções: Gerir, Desempenho e Atividade (o menu continua a poder
  ser recolhido só com ícones).
- Atalhos de teclado: F1 (Acerca), F5 (Atualizar), Ctrl+I (Mais informações),
  Ctrl+Tab / Ctrl+Shift+Tab (página seguinte / anterior) e Ctrl+Q (Sair).
- Opções `--help` e `--version` na linha de comandos e página de manual `mainuan-otimizador(1)`.
- Metadados AppStream, para aparecer corretamente nas lojas de software.
- A adição do utilizador ao grupo `systemd-journal` fica registada no Histórico.

### Alterado

- Os «Registos →» de Serviços, Diagnóstico e Resumo abrem a nova página Registos já filtrada,
  em vez de uma janela à parte.
- O Diagnóstico usa botões para o período e mostra quando o erro apareceu pela primeira e
  pela última vez.
- O tema claro/escuro é lido através do portal XDG (padrão freedesktop), com alternativas
  para o Plasma e para as definições GTK.
- Traduções revistas e limpas (pt-PT, pt-BR, en, es, fr); corrigidos vários erros de
  concordância em pt-BR («Últimas inicializações», «na inicialização»…).
- Caixas de seleção e interruptores redesenhados com as cores da aplicação.

### Removido

- Página **Memória** (gestão de swap, zram e zswap) e o serviço de arranque que aplicava essa
  configuração. Ao atualizar a partir da 2.x, a ligação do serviço antigo, a pasta
  `/etc/mainuan-otimizador` e o ficheiro `/swapfile.mainuan` (quando não está em uso) são
  removidos automaticamente.

## [2.0] - 2026-11-26
### Novo
- Menus Resumo, Serviços, Diagnóstico, Otimização, Análise de arranque e Histórico.
- Gestão de serviços systemd com confirmação e uma só palavra-passe por lote.
- Diagnóstico com reparação de erros do sistema.
- Histórico de alterações com opção de desfazer.
- Aviso "Por favor aguarde" durante as leituras do sistema.
### Alterado
- Menu Memória (swap, zram, zswap) mantido.
- Idioma detetado automaticamente: pt-PT, pt-BR, en, es, fr (outros idiomas usam inglês).
### Removido
- Menus Painel, Otimizador, Arranque e Processos.

## 🎉 Lançamento inicial --> [1.1.2] - 2026-11-19

### Estado da versão
- Painel com consumo em tempo real de CPU, memória, cache e swap.
- Gestão de swap, zram e zswap com modo automático e modo manual.
- Otimização de RAM, CPU e navegador.
- Gestão de programas e serviços que iniciam com o sistema.
- Interface em português (PT), inglês, espanhol, francês e português (BR).

## Author

Desenvolvido e mantido por David Caixinha

## Contribute

To report bugs or request features:
- **Issues**: https://github.com/mainuan/mainuan-otimizador/issues
- **Discussions**: https://github.com/mainuan/mainuan-otimizador/discussions
- **Email**: info@mainuanlinux.com
