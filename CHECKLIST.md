# Checklist de entrega — Projeto 0

## Infraestrutura
- [x] `terraform apply` cria o serviço PostgreSQL, database e usuário na Aiven.
- [x] Nenhum token, senha ou nome de projeto sensível está fixo nos arquivos `.tf`.
- [x] Outputs sensíveis estão marcados como `sensitive`.
- [ ] `terraform destroy` foi testado e remove os recursos criados, quando autorizado.

## Pipeline
- [ ] Pull request executa `fmt -check`, `validate` e `plan`.
- [ ] Apply ocorre na `main` após aprovação manual.
- [x] State remoto configurado para persistir entre execuções.

## Aplicação
- [x] URL pública no Render permite criar, listar, editar e excluir empréstimos.
- [x] Os dados permanecem após reiniciar ou atualizar a aplicação.
- [x] `/healthz` responde 200 com o banco ativo e 503 sem conexão.
- [x] Os cinco campos do tema aparecem no banco, formulário, listagem e testes.

## Segurança e custo
- [x] Serviços utilizam plano gratuito, sem cartão cadastrado.
- [ ] Nenhum segredo foi enviado ao histórico do Git. (Pendente de verificação do histórico.)

## Documentação e apresentação
- [x] README explica como reproduzir o projeto.
- [x] ADR compara alternativas e justifica a Aiven.
- [x] Diagrama apresenta GitHub, Actions, Aiven, Render e state remoto.
- [ ] Vídeo individual de até 5 minutos demonstra o CRUD e explica a arquitetura.
