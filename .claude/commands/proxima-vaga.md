# Próxima vaga da fila

Atalho para quando a pessoa pede "qual a próxima vaga?", "vamos fazer mais uma" ou
`/proxima-vaga`. Precisa do radar funcionando (etapa 4).

1. Na pasta `radar/`, rode `python -I -X utf8 proxima_vaga.py`. Ele junta as vagas
   recomendadas de todos os relatórios, tira as que já estão no registro ou com
   pasta em `vagas/`, ordena por grupo e pontuação e confere se a melhor segue
   aberta (as fechadas ele registra sozinho).
2. Mostre em poucas linhas a escolhida e as alternativas: cargo, empresa, grupo,
   pontuação, ganho, há quantos dias espera e se segue aberta. Quando o site não
   permite conferir (Gupy, página própria), diga isso e abra o link para checar.
3. Pergunte se faz esta. Se ela não quiser, registre com
   `python -I -X utf8 proxima_vaga.py --marcar "<link>" --status pulada --obs "<motivo>"`
   e mostre a seguinte. O motivo ajuda a calibrar o radar: se o mesmo motivo se
   repetir, proponha ajustar `radar/perfil.md`.
4. Com a vaga escolhida, siga `.claude/commands/vaga.md` do passo 1.
