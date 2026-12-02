# Arquitetura

```mermaid
flowchart LR
  Dev[Desenvolvedor] --> Repo[(GitHub: código)]
  Repo -->|Pull request| Plan[Actions: fmt, validate, plan]
  Repo -->|Main + aprovação| Apply[Actions: Terraform apply]
  Apply -->|API| Aiven[(PostgreSQL gerenciado na Aiven)]
  Apply -->|State remoto| GitLab[(GitLab: Terraform state)]
  Repo -->|Push em app/| CI[Actions: testes e deploy]
  CI --> Render[Render: aplicação Flask]
  Render -->|AIVEN_DB_URL| Aiven
  Usuario[Usuário] --> Render
```

## Fluxo dos dados

O usuário acessa a aplicação publicada no Render. A aplicação Flask executa as operações CRUD e consulta o PostgreSQL gerenciado na Aiven. A data prevista de devolução é armazenada como tipo `DATE`, enquanto os demais campos identificam o equipamento, o responsável, o setor e a situação do empréstimo.

## Caminho dos segredos

| Segredo | Local de armazenamento | Utilização |
|---|---|---|
| `AIVEN_API_TOKEN` e `AIVEN_PROJECT` | GitHub Actions Secrets | Autenticação e identificação do projeto Aiven |
| `TF_STATE_ADDRESS`, `TF_STATE_USERNAME`, `TF_STATE_PASSWORD` | GitHub Actions Secrets | Acesso ao state remoto no GitLab |
| `RENDER_DEPLOY_HOOK_URL`, `APP_HEALTHCHECK_URL` | GitHub Actions Secrets | Deploy e verificação da aplicação |
| `AIVEN_DB_URL` | Environment Variables do Render | Conexão da aplicação com o PostgreSQL |
