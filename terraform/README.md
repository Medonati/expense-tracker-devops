# Terraform Infrastructure as Code

This directory contains Terraform learning environments, AWS infrastructure labs and reusable modules. It records the progression from local Terraform experiments to modular AWS infrastructure definitions.

## Directory layout

| Path | Purpose |
|---|---|
| `labs/local/` | Local provider experiments and environment examples |
| `labs/local/file/` | `local_file` resource experiment and Terraform test |
| `labs/aws/environments/dev/` | AWS development lab composition |
| `labs/aws/modules/networking/` | VPC, subnet, internet gateway and route table resources |
| `labs/aws/modules/security/` | Security group module |
| `labs/aws/modules/compute/` | EC2 instance module |
| `labs/aws/modules/storage/` | Storage module |
| `labs/aws/modules/ecr/` | ECR repository module |
| `environments/prod/` | Separate local-provider example using a production-named state key; not a provisioned AWS production environment |

## Terraform workflow

From the intended lab directory:

```bash
terraform fmt -check -recursive
terraform init
terraform validate
terraform plan
```

Apply only after reviewing the plan and confirming the target account, region, backend and expected cost. Do not run `terraform apply` or `destroy` as a documentation check.

## State and credentials

The AWS development lab declares an S3 remote backend with state locking and assumes an IAM execution role. The exact backend, account and role values are environment-specific configuration and should be reviewed before use.

Never commit access keys, private keys, populated sensitive variable files, local state or state backups. Use an approved identity/role mechanism and protect remote state access.

## Lab security and operational boundaries

The AWS lab is a learning environment, not a hardened production baseline. The current security-group module allows SSH from `0.0.0.0/0`; restrict this to trusted source ranges before using the configuration beyond an isolated lab. The ECR module currently uses mutable image tags and `force_delete = true`; review both settings before adopting the module for a persistent or production registry.

## Configuration review note

The `environments/prod/main.tf` example currently selects the `local` provider and declares an S3 backend whose key includes `prod`. Its `module.file` source resolves to `terraform/modules/file`, but that module directory is not present in the current repository tree. Treat this directory as an incomplete example, not a validated deployable environment. The reference has not been changed as part of this documentation-only audit.

## Important scope note

The presence of Terraform configuration demonstrates infrastructure definitions, not that the infrastructure is currently provisioned or still running. Check the relevant workspace, backend, state and plan before making operational claims. AWS resources may incur charges; review cost and Free Tier eligibility before provisioning.
