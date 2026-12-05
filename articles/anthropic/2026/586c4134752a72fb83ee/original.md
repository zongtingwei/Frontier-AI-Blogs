# Manage the Claude Platform with Terraform

Source: https://claude.com/changelog/manage-claude-platform-with-terraform

You can now manage Claude Platform resources as code with the Anthropic Terraform provider, in beta. Changes follow the same review, plan, and apply steps as the rest of your infrastructure.

The provider covers organization resources, such as workspaces, service accounts, and Workload Identity Federation issuers and rules. It also covers Claude Managed Agents resources, such as agents, environments, vaults, and skills.

Install the new official Terraform provider from the [Terraform Registry](https://registry.terraform.io/providers/anthropics/anthropic/latest) with `source = "anthropics/anthropic"`. You can find the source code in the [GitHub repository](https://github.com/anthropics/terraform-provider-anthropic). Resource types and arguments can change during the beta.
