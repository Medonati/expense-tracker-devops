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
| `environments/prod/` | Environment configuration files; inspect before use |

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

## Important scope note

The presence of Terraform configuration demonstrates infrastructure definitions, not that the infrastructure is currently provisioned or still running. Check the relevant workspace, backend, state and plan before making operational claims. AWS resources may incur charges; review cost and Free Tier eligibility before provisioning.
