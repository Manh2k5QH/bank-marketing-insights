# BA diagrams

The diagrams distinguish implemented research evidence from an unimplemented operational proposal. They do not assert a bank’s current operating process. English labels use the report’s sage/charcoal design system.

| Diagram | Editable file | Preview |
|---|---|---|
| Implemented research workflow | [Process file](bank_telemarketing_process.drawio) | [SVG](research.svg) |
| Proposed pre-dial controls | [Process file](bank_telemarketing_process.drawio) | [SVG](contact.svg) |
| Implemented semantic model | [Analysis file](analysis_delivery.drawio) | [SVG](semantic.svg) |
| Ordered validation | [Analysis file](analysis_delivery.drawio) | [SVG](validation.svg) |
| Proposed controlled pilot | [Analysis file](analysis_delivery.drawio) | [SVG](pilot.svg) |

SQL and Python independently read the original CSV. Three dimensions filter FactCampaign; ModelBenchmark is disconnected. The source has no stable customer ID, full date, consent or cost data. CRM controls and pilot steps are requirements, not deployed capabilities.

Open either .drawio file in diagrams.net and choose its page. SVGs are static previews of the same content. Business rules and acceptance details remain in the [BRD](../BRD.md), [rules](../business_rules.md) and [UAT registry](../RTM_test_cases_and_UAT.md).
