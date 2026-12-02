# Checklist de entrega — Projeto 0

## Infraestrutura
- [ ] `terraform apply` cria o serviço PostgreSQL, database e usuário na Aiven.
- [ ] Nenhum token, senha ou nome de projeto sensível está fixo nos arquivos `.tf`.
- [ ] Outputs sensíveis estão marcados como `sensitive`.
- [ ] `terraform destroy` foi testado e remove os recursos criados, quando autorizado.

## Pipeline
- [ ] Pull request executa `fmt -check`, `validate` e `plan`.
- [ ] Apply ocorre na `main` após aprovação manual.
- [ ] State remoto persiste entre execuções.

## Aplicação
- [ ] URL pública no Render permite criar, listar, editar e excluir empréstimos.
- [ ] Os dados permanecem após reiniciar a aplicação.
- [ ] `/healthz` responde 200 com o banco ativo e 503 sem conexão.
- [ ] Os cinco campos do tema aparecem no banco, formulário, listagem e testes.

## Segurança e custo
- [ ] Serviços utilizam plano gratuito, sem cartão cadastrado.
- [ ] Nenhum segredo foi enviado ao histórico do Git.

## Documentação e apresentação
- [ ] README explica como reproduzir o projeto.
- [ ] ADR compara alternativas e justifica a Aiven.
- [ ] Diagrama apresenta GitHub, Actions, Aiven, Render e state remoto.
- [ ] Vídeo individual de até 5 minutos demonstra o CRUD e explica a arquitetura.
