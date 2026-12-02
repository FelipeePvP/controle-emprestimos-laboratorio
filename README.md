# Controle de Empréstimos de Equipamentos de Laboratório

Projeto individual — Projeto 0: CRUD sobre PostgreSQL gerenciado (Aiven + Terraform).

Aplicação web simples para registrar empréstimos de equipamentos utilizados em laboratórios. Permite cadastrar, listar, editar e excluir empréstimos. Os dados são armazenados em PostgreSQL gerenciado na Aiven, provisionado por Terraform e operado por pipelines do GitHub Actions.

## Campos do cadastro

Cada empréstimo contém cinco campos próprios do tema:
- **Equipamento:** nome do equipamento emprestado.
- **Responsável:** pessoa que retirou o equipamento.
- **Setor/laboratório:** local relacionado ao empréstimo.
- **Data prevista para devolução:** campo do tipo data.
- **Status:** Em andamento, Devolvido ou Atrasado.

## Tecnologias

- Python e Flask
- PostgreSQL gerenciado na Aiven
- Terraform
- GitHub Actions
- GitLab para state remoto do Terraform
- Render para publicação

## Estrutura

- `app/`: aplicação Flask, templates, acesso ao banco e testes.
- `terraform/`: provider e recursos da Aiven.
- `.github/workflows/`: validação/planejamento, apply, destroy e CI/CD.
- `docs/adr-001.md`: decisão arquitetural.
- `docs/arquitetura.md`: diagrama e fluxo dos segredos.
- `CHECKLIST.md`: critérios de aceite.

## Configuração e publicação

1. Utilize o repositório GitHub deste projeto, com os arquivos organizados conforme a estrutura apresentada.
2. Crie um projeto na Aiven e gere um token de API.
3. Crie um projeto vazio no GitLab para armazenar o state remoto do Terraform.
4. Configure no GitHub os secrets `AIVEN_API_TOKEN`, `AIVEN_PROJECT`, `TF_STATE_ADDRESS`, `TF_STATE_USERNAME`, `TF_STATE_PASSWORD`, `RENDER_DEPLOY_HOOK_URL` e `APP_HEALTHCHECK_URL`.
5. Configure as variables PG_PLAN e SERVICE_NAME. Use PG_PLAN=free-1-1gb e SERVICE_NAME conforme o padrão equipe-<número>-pg exigido no enunciado.
6. Crie o Environment `production` e configure a aprovação manual exigida pelo enunciado. Em trabalho individual, combine previamente com o professor ou outro revisor autorizado quem fará essa aprovação.
7. Execute o workflow **Terraform - Apply** e confira o serviço PostgreSQL na Aiven.
8. Crie um Web Service no Render usando Docker e diretório raiz `app`.
9. Configure `AIVEN_DB_URL` no Render com a URI do PostgreSQL e o database `appdb`; habilite `/healthz` como health check e configure o deploy hook.
10. Faça push das alterações em `app/` na branch `main`; o workflow executará testes, deploy e health check.

Consulte o README do enunciado/modelo e as configurações dos workflows para os detalhes de cada tela e variável. Não coloque tokens, senhas, URI ou arquivos `.tfvars` no repositório.

## Rotas principais

- `GET /`: formulário e listagem dos empréstimos.
- `POST /emprestimos`: cria um empréstimo.
- `GET /emprestimos/<id>/editar`: abre a edição.
- `POST /emprestimos/<id>`: atualiza.
- `POST /emprestimos/<id>/excluir`: exclui.
- `GET /api/emprestimos`: retorna os registros em JSON.
- `GET /healthz`: retorna HTTP 200 quando o banco responde e 503 quando está indisponível.

## Testes

O workflow `App - Testes e deploy` inicia um PostgreSQL temporário, instala as dependências, executa o lint e os testes automatizados. Os testes cobrem criação, listagem, edição, exclusão, validação dos campos e health check.

## Execução de infraestrutura

O Terraform deve ser executado exclusivamente pelo GitHub Actions, conforme a restrição do trabalho. O workflow de plan valida alterações em pull requests; o apply ocorre na `main` após aprovação; o destroy é manual e deve ser usado somente quando autorizado e após a avaliação.
