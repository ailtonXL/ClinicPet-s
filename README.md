# ClinicPet-s

Scaffold inicial de um SaaS de gestão veterinária com Django, preparado para crescer com foco em segurança, responsividade e desenvolvimento orientado a testes.

## Arquitetura inicial

- Monólito Django com organização por apps em `apps/`
- Settings separados por ambiente em `config/settings/`
- Apps iniciais:
  - `accounts`
  - `clinics`
  - `tutors`
  - `pets`
  - `appointments`
  - `inventory`
  - `billing`
  - `audit`
- Dashboard inicial mobile-first em templates Django + Bootstrap

## Módulo obrigatório de estoque

`apps/inventory` inclui estruturas iniciais para:

- `MaterialCategory`
- `Material` (com estoque mínimo)
- `MaterialBatch` (preparo para lote/validade)
- `InventoryMovement` (entrada, saída e ajuste)

Regras críticas cobertas por testes:

- cálculo de estoque atual
- bloqueio de saída acima do estoque disponível

## Segurança de base

- variáveis de ambiente para segredos e ambiente
- headers e cookies seguros por default (produção)
- validação de senha nativa do Django
- app `audit` para trilha de auditoria
- base de permissões por papéis no modelo `User`

## Setup local

```bash
make install
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
make run
```

## Testes e qualidade

```bash
make lint
make test
```

Ferramentas configuradas:

- `pytest`, `pytest-django`, `pytest-cov`
- `factory-boy`
- `ruff`
- GitHub Actions (`.github/workflows/ci.yml`)

## Docker (desenvolvimento)

```bash
docker compose up
```

## Próximos passos sugeridos

1. Evoluir para estratégia multi-clínica (tenant-aware)
2. Adicionar API DRF e autenticação robusta (MFA/rotinas de segurança)
3. Expandir testes de integração e políticas de autorização
4. Incluir fluxo completo de compras, consumo e alertas de validade/ruptura
