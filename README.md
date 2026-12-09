# PydanticAI: Building Production-Grade AI Agents — Code Snippets

This repository contains all the code snippets extracted from the book **PydanticAI: Building Production-Grade AI Agents**, a comprehensive guide to [PydanticAI](https://ai.pydantic.dev/), the Python agent framework that brings the rigor and developer experience of Pydantic to building LLM-powered applications and AI agents.

The 256 snippets are organized by chapter and mirror the structure of the book, covering everything from the core abstractions of PydanticAI (models, messages, and agents) to structured outputs, tool calling, dependency injection, multi-agent systems, testing, observability, security guardrails, deployment, RAG, multimodal agents, voice conversations, agent memory, and advanced architecture patterns.

## How the snippets are organized

- Each chapter has its own directory (e.g. `chapter-05-tool-calling-and-agent-capabilities/`).
- Snippet files are named `snNNN-<section-slug>.<ext>`, where `NNN` is the sequential snippet number in the book and the extension reflects the language (`py`, `sh`, `yaml`, `mmd` for Mermaid diagrams, `dockerfile`, `json`, etc.).
- The full listing below links every file to its chapter and section title.

## Contents

| Chapter | Topic |
| --- | --- |
| [Chapter 2](#chapter-2-foundations-of-pydanticai) | Foundations of PydanticAI |
| [Chapter 3](#chapter-3-models-prompts-and-messages) | Models, Prompts and Messages |
| [Chapter 4](#chapter-4-structured-outputs-and-type-safety) | Structured Outputs and Type Safety |
| [Chapter 5](#chapter-5-tool-calling-and-agent-capabilities) | Tool Calling and Agent Capabilities |
| [Chapter 6](#chapter-6-agents-dependencies-and-dependency-injection) | Agents, Dependencies and Dependency Injection |
| [Chapter 7](#chapter-7-workflows-and-multi-agent-systems) | Workflows and Multi-Agent Systems |
| [Chapter 8](#chapter-8-testing-debugging-and-observability) | Testing, Debugging and Observability |
| [Chapter 9](#chapter-9-performance-optimization-and-scaling) | Performance Optimization and Scaling |
| [Chapter 10](#chapter-10-security-safety-and-guardrails) | Security, Safety and Guardrails |
| [Chapter 11](#chapter-11-deployment-monitoring-and-production-patterns) | Deployment, Monitoring and Production Patterns |
| [Chapter 12](#chapter-12-real-world-case-studies-and-future-directions) | Real-World Case Studies and Future Directions |
| [Chapter 13](#chapter-13-rag-and-knowledge-integration) | RAG and Knowledge Integration |
| [Chapter 14](#chapter-14-multimodal-ai-agents) | Multimodal AI Agents |
| [Chapter 15](#chapter-15-agent-evaluation-and-continuous-improvement) | Agent Evaluation and Continuous Improvement |
| [Chapter 16](#chapter-16-real-time-voice-conversations-with-pydanticai) | Real-Time Voice Conversations with PydanticAI |
| [Chapter 17](#chapter-17-agent-memory-and-long-term-state) | Agent Memory and Long-Term State |
| [Chapter 18](#chapter-18-advanced-multi-agent-architecture-patterns) | Advanced Multi-Agent Architecture Patterns |

> Note: the book's Chapter 1 is introductory material without code; snippets begin in Chapter 2. A machine-readable index of all snippets is available in [`index.json`](index.json).

---

# Extracted snippets — 256 blocks

## Chapter 2: Foundations of PydanticAI

- [`chapter-02-foundations-of-pydanticai/sn001-getting-started-installation-and-setup.sh`](chapter-02-foundations-of-pydanticai/sn001-getting-started-installation-and-setup.sh) — Getting Started: Installation and Setup `bash`
- [`chapter-02-foundations-of-pydanticai/sn002-getting-started-installation-and-setup.sh`](chapter-02-foundations-of-pydanticai/sn002-getting-started-installation-and-setup.sh) — Getting Started: Installation and Setup `bash`
- [`chapter-02-foundations-of-pydanticai/sn003-getting-started-installation-and-setup.sh`](chapter-02-foundations-of-pydanticai/sn003-getting-started-installation-and-setup.sh) — Getting Started: Installation and Setup `bash`
- [`chapter-02-foundations-of-pydanticai/sn004-getting-started-installation-and-setup.sh`](chapter-02-foundations-of-pydanticai/sn004-getting-started-installation-and-setup.sh) — Getting Started: Installation and Setup `bash`
- [`chapter-02-foundations-of-pydanticai/sn005-the-core-abstractions-models-messages-and-agents.py`](chapter-02-foundations-of-pydanticai/sn005-the-core-abstractions-models-messages-and-agents.py) — The Core Abstractions: Models, Messages and Agents `python`
- [`chapter-02-foundations-of-pydanticai/sn006-the-core-abstractions-models-messages-and-agents.py`](chapter-02-foundations-of-pydanticai/sn006-the-core-abstractions-models-messages-and-agents.py) — The Core Abstractions: Models, Messages and Agents `python`
- [`chapter-02-foundations-of-pydanticai/sn007-your-first-agent-a-complete-walkthrough.py`](chapter-02-foundations-of-pydanticai/sn007-your-first-agent-a-complete-walkthrough.py) — Your First Agent: A Complete Walkthrough `python`
- [`chapter-02-foundations-of-pydanticai/sn008-your-first-agent-a-complete-walkthrough.py`](chapter-02-foundations-of-pydanticai/sn008-your-first-agent-a-complete-walkthrough.py) — Your First Agent: A Complete Walkthrough `python`
- [`chapter-02-foundations-of-pydanticai/sn009-your-first-agent-a-complete-walkthrough.py`](chapter-02-foundations-of-pydanticai/sn009-your-first-agent-a-complete-walkthrough.py) — Your First Agent: A Complete Walkthrough `python`
- [`chapter-02-foundations-of-pydanticai/sn010-adding-structure-instructions-and-system-prompts.py`](chapter-02-foundations-of-pydanticai/sn010-adding-structure-instructions-and-system-prompts.py) — Adding Structure: Instructions and System Prompts `python`
- [`chapter-02-foundations-of-pydanticai/sn011-adding-structure-instructions-and-system-prompts.py`](chapter-02-foundations-of-pydanticai/sn011-adding-structure-instructions-and-system-prompts.py) — Adding Structure: Instructions and System Prompts `python`
- [`chapter-02-foundations-of-pydanticai/sn012-adding-structure-instructions-and-system-prompts.py`](chapter-02-foundations-of-pydanticai/sn012-adding-structure-instructions-and-system-prompts.py) — Adding Structure: Instructions and System Prompts `python`
- [`chapter-02-foundations-of-pydanticai/sn013-configuration-and-environment-variables.py`](chapter-02-foundations-of-pydanticai/sn013-configuration-and-environment-variables.py) — Configuration and Environment Variables `python`
- [`chapter-02-foundations-of-pydanticai/sn014-configuration-and-environment-variables.py`](chapter-02-foundations-of-pydanticai/sn014-configuration-and-environment-variables.py) — Configuration and Environment Variables `python`
- [`chapter-02-foundations-of-pydanticai/sn015-configuration-and-environment-variables.py`](chapter-02-foundations-of-pydanticai/sn015-configuration-and-environment-variables.py) — Configuration and Environment Variables `python`
- [`chapter-02-foundations-of-pydanticai/sn016-configuration-and-environment-variables.py`](chapter-02-foundations-of-pydanticai/sn016-configuration-and-environment-variables.py) — Configuration and Environment Variables `python`
- [`chapter-02-foundations-of-pydanticai/sn017-understanding-the-pydantic-connection.py`](chapter-02-foundations-of-pydanticai/sn017-understanding-the-pydantic-connection.py) — Understanding the Pydantic Connection `python`
- [`chapter-02-foundations-of-pydanticai/sn018-built-in-capabilities.py`](chapter-02-foundations-of-pydanticai/sn018-built-in-capabilities.py) — Built-in Capabilities `python`
- [`chapter-02-foundations-of-pydanticai/sn019-built-in-capabilities.py`](chapter-02-foundations-of-pydanticai/sn019-built-in-capabilities.py) — Built-in Capabilities `python`
- [`chapter-02-foundations-of-pydanticai/sn020-built-in-capabilities.py`](chapter-02-foundations-of-pydanticai/sn020-built-in-capabilities.py) — Built-in Capabilities `python`
- [`chapter-02-foundations-of-pydanticai/sn021-built-in-capabilities.py`](chapter-02-foundations-of-pydanticai/sn021-built-in-capabilities.py) — Built-in Capabilities `python`
- [`chapter-02-foundations-of-pydanticai/sn022-native-tools-via-capabilities.py`](chapter-02-foundations-of-pydanticai/sn022-native-tools-via-capabilities.py) — Native Tools via Capabilities `python`
- [`chapter-02-foundations-of-pydanticai/sn023-custom-capabilities.py`](chapter-02-foundations-of-pydanticai/sn023-custom-capabilities.py) — Custom Capabilities `python`
- [`chapter-02-foundations-of-pydanticai/sn024-http-client-lifecycle-and-resource-management.py`](chapter-02-foundations-of-pydanticai/sn024-http-client-lifecycle-and-resource-management.py) — HTTP Client Lifecycle and Resource Management `python`
- [`chapter-02-foundations-of-pydanticai/sn025-http-client-lifecycle-and-resource-management.py`](chapter-02-foundations-of-pydanticai/sn025-http-client-lifecycle-and-resource-management.py) — HTTP Client Lifecycle and Resource Management `python`
- [`chapter-02-foundations-of-pydanticai/sn026-concurrency-and-rate-limiting.py`](chapter-02-foundations-of-pydanticai/sn026-concurrency-and-rate-limiting.py) — Concurrency and Rate Limiting `python`
- [`chapter-02-foundations-of-pydanticai/sn027-fallback-models-for-resilience.py`](chapter-02-foundations-of-pydanticai/sn027-fallback-models-for-resilience.py) — Fallback Models for Resilience `python`
- [`chapter-02-foundations-of-pydanticai/sn028-fallback-models-for-resilience.py`](chapter-02-foundations-of-pydanticai/sn028-fallback-models-for-resilience.py) — Fallback Models for Resilience `python`
- [`chapter-02-foundations-of-pydanticai/sn029-fallback-models-for-resilience.py`](chapter-02-foundations-of-pydanticai/sn029-fallback-models-for-resilience.py) — Fallback Models for Resilience `python`
- [`chapter-02-foundations-of-pydanticai/sn030-fallback-models-for-resilience.py`](chapter-02-foundations-of-pydanticai/sn030-fallback-models-for-resilience.py) — Fallback Models for Resilience `python`

## Chapter 3: Models, Prompts and Messages

- [`chapter-03-models-prompts-and-messages/sn031-supported-llm-providers-and-model-selection.py`](chapter-03-models-prompts-and-messages/sn031-supported-llm-providers-and-model-selection.py) — Supported LLM Providers and Model Selection `python`
- [`chapter-03-models-prompts-and-messages/sn032-the-message-protocol-system-user-and-assistant-messages.py`](chapter-03-models-prompts-and-messages/sn032-the-message-protocol-system-user-and-assistant-messages.py) — The Message Protocol: System, User and Assistant Messages `python`
- [`chapter-03-models-prompts-and-messages/sn033-the-message-protocol-system-user-and-assistant-messages.py`](chapter-03-models-prompts-and-messages/sn033-the-message-protocol-system-user-and-assistant-messages.py) — The Message Protocol: System, User and Assistant Messages `python`
- [`chapter-03-models-prompts-and-messages/sn034-the-message-protocol-system-user-and-assistant-messages.py`](chapter-03-models-prompts-and-messages/sn034-the-message-protocol-system-user-and-assistant-messages.py) — The Message Protocol: System, User and Assistant Messages `python`
- [`chapter-03-models-prompts-and-messages/sn035-the-message-protocol-system-user-and-assistant-messages.mmd`](chapter-03-models-prompts-and-messages/sn035-the-message-protocol-system-user-and-assistant-messages.mmd) — The Message Protocol: System, User and Assistant Messages `mermaid`
- [`chapter-03-models-prompts-and-messages/sn036-the-message-protocol-system-user-and-assistant-messages.py`](chapter-03-models-prompts-and-messages/sn036-the-message-protocol-system-user-and-assistant-messages.py) — The Message Protocol: System, User and Assistant Messages `python`
- [`chapter-03-models-prompts-and-messages/sn037-the-message-protocol-system-user-and-assistant-messages.py`](chapter-03-models-prompts-and-messages/sn037-the-message-protocol-system-user-and-assistant-messages.py) — The Message Protocol: System, User and Assistant Messages `python`
- [`chapter-03-models-prompts-and-messages/sn038-prompt-engineering-within-pydanticai.py`](chapter-03-models-prompts-and-messages/sn038-prompt-engineering-within-pydanticai.py) — Prompt Engineering Within PydanticAI `python`
- [`chapter-03-models-prompts-and-messages/sn039-prompt-engineering-within-pydanticai.py`](chapter-03-models-prompts-and-messages/sn039-prompt-engineering-within-pydanticai.py) — Prompt Engineering Within PydanticAI `python`
- [`chapter-03-models-prompts-and-messages/sn040-temperature-top-p-and-other-hyperparameters.py`](chapter-03-models-prompts-and-messages/sn040-temperature-top-p-and-other-hyperparameters.py) — Temperature, Top-P and Other Hyperparameters `python`
- [`chapter-03-models-prompts-and-messages/sn041-temperature-top-p-and-other-hyperparameters.py`](chapter-03-models-prompts-and-messages/sn041-temperature-top-p-and-other-hyperparameters.py) — Temperature, Top-P and Other Hyperparameters `python`
- [`chapter-03-models-prompts-and-messages/sn042-temperature-top-p-and-other-hyperparameters.py`](chapter-03-models-prompts-and-messages/sn042-temperature-top-p-and-other-hyperparameters.py) — Temperature, Top-P and Other Hyperparameters `python`
- [`chapter-03-models-prompts-and-messages/sn043-streaming-responses-and-real-time-output.py`](chapter-03-models-prompts-and-messages/sn043-streaming-responses-and-real-time-output.py) — Streaming Responses and Real-Time Output `python`
- [`chapter-03-models-prompts-and-messages/sn044-streaming-responses-and-real-time-output.py`](chapter-03-models-prompts-and-messages/sn044-streaming-responses-and-real-time-output.py) — Streaming Responses and Real-Time Output `python`
- [`chapter-03-models-prompts-and-messages/sn045-streaming-responses-and-real-time-output.py`](chapter-03-models-prompts-and-messages/sn045-streaming-responses-and-real-time-output.py) — Streaming Responses and Real-Time Output `python`
- [`chapter-03-models-prompts-and-messages/sn046-streaming-responses-and-real-time-output.py`](chapter-03-models-prompts-and-messages/sn046-streaming-responses-and-real-time-output.py) — Streaming Responses and Real-Time Output `python`
- [`chapter-03-models-prompts-and-messages/sn047-usage-limits-and-cost-control.py`](chapter-03-models-prompts-and-messages/sn047-usage-limits-and-cost-control.py) — Usage Limits and Cost Control `python`

## Chapter 4: Structured Outputs and Type Safety

- [`chapter-04-structured-outputs-and-type-safety/sn048-pydantic-models-as-response-schemas.py`](chapter-04-structured-outputs-and-type-safety/sn048-pydantic-models-as-response-schemas.py) — Pydantic Models as Response Schemas `python`
- [`chapter-04-structured-outputs-and-type-safety/sn049-the-structured-output-pipeline.mmd`](chapter-04-structured-outputs-and-type-safety/sn049-the-structured-output-pipeline.mmd) — The Structured Output Pipeline `mermaid`
- [`chapter-04-structured-outputs-and-type-safety/sn050-validation-and-error-handling.py`](chapter-04-structured-outputs-and-type-safety/sn050-validation-and-error-handling.py) — Validation and Error Handling `python`
- [`chapter-04-structured-outputs-and-type-safety/sn051-validation-and-error-handling.py`](chapter-04-structured-outputs-and-type-safety/sn051-validation-and-error-handling.py) — Validation and Error Handling `python`
- [`chapter-04-structured-outputs-and-type-safety/sn052-validation-and-error-handling.py`](chapter-04-structured-outputs-and-type-safety/sn052-validation-and-error-handling.py) — Validation and Error Handling `python`
- [`chapter-04-structured-outputs-and-type-safety/sn053-validation-and-error-handling.py`](chapter-04-structured-outputs-and-type-safety/sn053-validation-and-error-handling.py) — Validation and Error Handling `python`
- [`chapter-04-structured-outputs-and-type-safety/sn054-validation-and-error-handling.py`](chapter-04-structured-outputs-and-type-safety/sn054-validation-and-error-handling.py) — Validation and Error Handling `python`
- [`chapter-04-structured-outputs-and-type-safety/sn055-validation-and-error-handling.py`](chapter-04-structured-outputs-and-type-safety/sn055-validation-and-error-handling.py) — Validation and Error Handling `python`
- [`chapter-04-structured-outputs-and-type-safety/sn056-complex-nested-types-and-enums.py`](chapter-04-structured-outputs-and-type-safety/sn056-complex-nested-types-and-enums.py) — Complex Nested Types and Enums `python`
- [`chapter-04-structured-outputs-and-type-safety/sn057-complex-nested-types-and-enums.py`](chapter-04-structured-outputs-and-type-safety/sn057-complex-nested-types-and-enums.py) — Complex Nested Types and Enums `python`
- [`chapter-04-structured-outputs-and-type-safety/sn058-complex-nested-types-and-enums.py`](chapter-04-structured-outputs-and-type-safety/sn058-complex-nested-types-and-enums.py) — Complex Nested Types and Enums `python`
- [`chapter-04-structured-outputs-and-type-safety/sn059-nativeoutput-leveraging-provider-side-structured-outputs.py`](chapter-04-structured-outputs-and-type-safety/sn059-nativeoutput-leveraging-provider-side-structured-outputs.py) — NativeOutput: Leveraging Provider-Side Structured Outputs `python`
- [`chapter-04-structured-outputs-and-type-safety/sn060-nativeoutput-leveraging-provider-side-structured-outputs.py`](chapter-04-structured-outputs-and-type-safety/sn060-nativeoutput-leveraging-provider-side-structured-outputs.py) — NativeOutput: Leveraging Provider-Side Structured Outputs `python`
- [`chapter-04-structured-outputs-and-type-safety/sn061-the-full-output-mode-menu.py`](chapter-04-structured-outputs-and-type-safety/sn061-the-full-output-mode-menu.py) — The Full Output-Mode Menu `python`
- [`chapter-04-structured-outputs-and-type-safety/sn062-fallback-strategies-and-best-practices.py`](chapter-04-structured-outputs-and-type-safety/sn062-fallback-strategies-and-best-practices.py) — Fallback Strategies and Best Practices `python`
- [`chapter-04-structured-outputs-and-type-safety/sn063-fallback-strategies-and-best-practices.py`](chapter-04-structured-outputs-and-type-safety/sn063-fallback-strategies-and-best-practices.py) — Fallback Strategies and Best Practices `python`
- [`chapter-04-structured-outputs-and-type-safety/sn064-fallback-strategies-and-best-practices.py`](chapter-04-structured-outputs-and-type-safety/sn064-fallback-strategies-and-best-practices.py) — Fallback Strategies and Best Practices `python`
- [`chapter-04-structured-outputs-and-type-safety/sn065-fallback-strategies-and-best-practices.py`](chapter-04-structured-outputs-and-type-safety/sn065-fallback-strategies-and-best-practices.py) — Fallback Strategies and Best Practices `python`

## Chapter 5: Tool Calling and Agent Capabilities

- [`chapter-05-tool-calling-and-agent-capabilities/sn066-defining-tools-with-type-safety.py`](chapter-05-tool-calling-and-agent-capabilities/sn066-defining-tools-with-type-safety.py) — Defining Tools with Type Safety `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn067-defining-tools-with-type-safety.py`](chapter-05-tool-calling-and-agent-capabilities/sn067-defining-tools-with-type-safety.py) — Defining Tools with Type Safety `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn068-automatic-parameter-extraction.py`](chapter-05-tool-calling-and-agent-capabilities/sn068-automatic-parameter-extraction.py) — Automatic Parameter Extraction `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn069-automatic-parameter-extraction.json`](chapter-05-tool-calling-and-agent-capabilities/sn069-automatic-parameter-extraction.json) — Automatic Parameter Extraction `json`
- [`chapter-05-tool-calling-and-agent-capabilities/sn070-automatic-parameter-extraction.py`](chapter-05-tool-calling-and-agent-capabilities/sn070-automatic-parameter-extraction.py) — Automatic Parameter Extraction `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn071-error-handling-in-tool-execution.py`](chapter-05-tool-calling-and-agent-capabilities/sn071-error-handling-in-tool-execution.py) — Error Handling in Tool Execution `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn072-error-handling-in-tool-execution.py`](chapter-05-tool-calling-and-agent-capabilities/sn072-error-handling-in-tool-execution.py) — Error Handling in Tool Execution `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn073-error-handling-in-tool-execution.py`](chapter-05-tool-calling-and-agent-capabilities/sn073-error-handling-in-tool-execution.py) — Error Handling in Tool Execution `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn074-real-world-tool-design-patterns.py`](chapter-05-tool-calling-and-agent-capabilities/sn074-real-world-tool-design-patterns.py) — Real-World Tool Design Patterns `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn075-real-world-tool-design-patterns.py`](chapter-05-tool-calling-and-agent-capabilities/sn075-real-world-tool-design-patterns.py) — Real-World Tool Design Patterns `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn076-real-world-tool-design-patterns.py`](chapter-05-tool-calling-and-agent-capabilities/sn076-real-world-tool-design-patterns.py) — Real-World Tool Design Patterns `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn077-real-world-tool-design-patterns.py`](chapter-05-tool-calling-and-agent-capabilities/sn077-real-world-tool-design-patterns.py) — Real-World Tool Design Patterns `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn078-real-world-tool-design-patterns.py`](chapter-05-tool-calling-and-agent-capabilities/sn078-real-world-tool-design-patterns.py) — Real-World Tool Design Patterns `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn079-toolsets-and-mcp-integration.py`](chapter-05-tool-calling-and-agent-capabilities/sn079-toolsets-and-mcp-integration.py) — Toolsets and MCP Integration `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn080-toolsets-and-mcp-integration.py`](chapter-05-tool-calling-and-agent-capabilities/sn080-toolsets-and-mcp-integration.py) — Toolsets and MCP Integration `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn081-progressive-disclosure-deferred-tools-and-tool-search.py`](chapter-05-tool-calling-and-agent-capabilities/sn081-progressive-disclosure-deferred-tools-and-tool-search.py) — Progressive Disclosure: Deferred Tools and Tool Search `python`
- [`chapter-05-tool-calling-and-agent-capabilities/sn082-tool-return-schemas.py`](chapter-05-tool-calling-and-agent-capabilities/sn082-tool-return-schemas.py) — Tool Return Schemas `python`

## Chapter 6: Agents, Dependencies and Dependency Injection

- [`chapter-06-agents-dependencies-and-dependency-injection/sn083-the-agent-model-lifecycle-and-state.py`](chapter-06-agents-dependencies-and-dependency-injection/sn083-the-agent-model-lifecycle-and-state.py) — The Agent Model: Lifecycle and State `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn084-the-agent-model-lifecycle-and-state.py`](chapter-06-agents-dependencies-and-dependency-injection/sn084-the-agent-model-lifecycle-and-state.py) — The Agent Model: Lifecycle and State `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn085-the-agent-model-lifecycle-and-state.py`](chapter-06-agents-dependencies-and-dependency-injection/sn085-the-agent-model-lifecycle-and-state.py) — The Agent Model: Lifecycle and State `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn086-dependency-injection-fundamentals.py`](chapter-06-agents-dependencies-and-dependency-injection/sn086-dependency-injection-fundamentals.py) — Dependency Injection Fundamentals `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn087-custom-dependency-providers.py`](chapter-06-agents-dependencies-and-dependency-injection/sn087-custom-dependency-providers.py) — Custom Dependency Providers `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn088-custom-dependency-providers.py`](chapter-06-agents-dependencies-and-dependency-injection/sn088-custom-dependency-providers.py) — Custom Dependency Providers `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn089-shared-dependencies-across-agents.py`](chapter-06-agents-dependencies-and-dependency-injection/sn089-shared-dependencies-across-agents.py) — Shared Dependencies Across Agents `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn090-architectural-patterns-for-complex-applications.py`](chapter-06-agents-dependencies-and-dependency-injection/sn090-architectural-patterns-for-complex-applications.py) — Architectural Patterns for Complex Applications `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn091-architectural-patterns-for-complex-applications.py`](chapter-06-agents-dependencies-and-dependency-injection/sn091-architectural-patterns-for-complex-applications.py) — Architectural Patterns for Complex Applications `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn092-architectural-patterns-for-complex-applications.py`](chapter-06-agents-dependencies-and-dependency-injection/sn092-architectural-patterns-for-complex-applications.py) — Architectural Patterns for Complex Applications `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn093-dynamic-instructions-and-system-prompts.py`](chapter-06-agents-dependencies-and-dependency-injection/sn093-dynamic-instructions-and-system-prompts.py) — Dynamic Instructions and System Prompts `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn094-dynamic-instructions-and-system-prompts.py`](chapter-06-agents-dependencies-and-dependency-injection/sn094-dynamic-instructions-and-system-prompts.py) — Dynamic Instructions and System Prompts `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn095-template-strings-for-agent-specs.yaml`](chapter-06-agents-dependencies-and-dependency-injection/sn095-template-strings-for-agent-specs.yaml) — Template Strings for Agent Specs `yaml`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn096-template-strings-for-agent-specs.py`](chapter-06-agents-dependencies-and-dependency-injection/sn096-template-strings-for-agent-specs.py) — Template Strings for Agent Specs `python`
- [`chapter-06-agents-dependencies-and-dependency-injection/sn097-validation-context.py`](chapter-06-agents-dependencies-and-dependency-injection/sn097-validation-context.py) — Validation Context `python`

## Chapter 7: Workflows and Multi-Agent Systems

- [`chapter-07-workflows-and-multi-agent-systems/sn098-sequential-agent-workflows.py`](chapter-07-workflows-and-multi-agent-systems/sn098-sequential-agent-workflows.py) — Sequential Agent Workflows `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn099-parallel-execution-patterns.py`](chapter-07-workflows-and-multi-agent-systems/sn099-parallel-execution-patterns.py) — Parallel Execution Patterns `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn100-multi-agent-communication-and-coordination.py`](chapter-07-workflows-and-multi-agent-systems/sn100-multi-agent-communication-and-coordination.py) — Multi-Agent Communication and Coordination `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn101-orchestrator-vs-handoff-architectures.mmd`](chapter-07-workflows-and-multi-agent-systems/sn101-orchestrator-vs-handoff-architectures.mmd) — Orchestrator vs. Handoff Architectures `mermaid`
- [`chapter-07-workflows-and-multi-agent-systems/sn102-orchestrator-vs-handoff-architectures.mmd`](chapter-07-workflows-and-multi-agent-systems/sn102-orchestrator-vs-handoff-architectures.mmd) — Orchestrator vs. Handoff Architectures `mermaid`
- [`chapter-07-workflows-and-multi-agent-systems/sn103-orchestrator-vs-handoff-architectures.py`](chapter-07-workflows-and-multi-agent-systems/sn103-orchestrator-vs-handoff-architectures.py) — Orchestrator vs. Handoff Architectures `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn104-state-management-across-agents.py`](chapter-07-workflows-and-multi-agent-systems/sn104-state-management-across-agents.py) — State Management Across Agents `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn105-state-management-across-agents.py`](chapter-07-workflows-and-multi-agent-systems/sn105-state-management-across-agents.py) — State Management Across Agents `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn106-graph-based-control-flow.py`](chapter-07-workflows-and-multi-agent-systems/sn106-graph-based-control-flow.py) — Graph-Based Control Flow `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn107-graph-based-control-flow.py`](chapter-07-workflows-and-multi-agent-systems/sn107-graph-based-control-flow.py) — Graph-Based Control Flow `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn108-step-by-step-walkthrough-durable-agent-with-dbos.sh`](chapter-07-workflows-and-multi-agent-systems/sn108-step-by-step-walkthrough-durable-agent-with-dbos.sh) — Step-by-Step Walkthrough: Durable Agent with DBOS `bash`
- [`chapter-07-workflows-and-multi-agent-systems/sn109-step-by-step-walkthrough-durable-agent-with-dbos.yaml`](chapter-07-workflows-and-multi-agent-systems/sn109-step-by-step-walkthrough-durable-agent-with-dbos.yaml) — Step-by-Step Walkthrough: Durable Agent with DBOS `yaml`
- [`chapter-07-workflows-and-multi-agent-systems/sn110-step-by-step-walkthrough-durable-agent-with-dbos.py`](chapter-07-workflows-and-multi-agent-systems/sn110-step-by-step-walkthrough-durable-agent-with-dbos.py) — Step-by-Step Walkthrough: Durable Agent with DBOS `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn111-step-by-step-walkthrough-durable-agent-with-dbos.py`](chapter-07-workflows-and-multi-agent-systems/sn111-step-by-step-walkthrough-durable-agent-with-dbos.py) — Step-by-Step Walkthrough: Durable Agent with DBOS `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn112-step-by-step-walkthrough-durable-agent-with-dbos.py`](chapter-07-workflows-and-multi-agent-systems/sn112-step-by-step-walkthrough-durable-agent-with-dbos.py) — Step-by-Step Walkthrough: Durable Agent with DBOS `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn113-step-by-step-walkthrough-durable-agent-with-dbos.py`](chapter-07-workflows-and-multi-agent-systems/sn113-step-by-step-walkthrough-durable-agent-with-dbos.py) — Step-by-Step Walkthrough: Durable Agent with DBOS `python`
- [`chapter-07-workflows-and-multi-agent-systems/sn114-step-by-step-walkthrough-durable-agent-with-dbos.py`](chapter-07-workflows-and-multi-agent-systems/sn114-step-by-step-walkthrough-durable-agent-with-dbos.py) — Step-by-Step Walkthrough: Durable Agent with DBOS `python`

## Chapter 8: Testing, Debugging and Observability

- [`chapter-08-testing-debugging-and-observability/sn115-testing-pydanticai-applications.py`](chapter-08-testing-debugging-and-observability/sn115-testing-pydanticai-applications.py) — Testing PydanticAI Applications `python`
- [`chapter-08-testing-debugging-and-observability/sn116-testing-pydanticai-applications.py`](chapter-08-testing-debugging-and-observability/sn116-testing-pydanticai-applications.py) — Testing PydanticAI Applications `python`
- [`chapter-08-testing-debugging-and-observability/sn117-testing-pydanticai-applications.py`](chapter-08-testing-debugging-and-observability/sn117-testing-pydanticai-applications.py) — Testing PydanticAI Applications `python`
- [`chapter-08-testing-debugging-and-observability/sn118-testing-pydanticai-applications.py`](chapter-08-testing-debugging-and-observability/sn118-testing-pydanticai-applications.py) — Testing PydanticAI Applications `python`
- [`chapter-08-testing-debugging-and-observability/sn119-mock-models-and-deterministic-testing.py`](chapter-08-testing-debugging-and-observability/sn119-mock-models-and-deterministic-testing.py) — Mock Models and Deterministic Testing `python`
- [`chapter-08-testing-debugging-and-observability/sn120-mock-models-and-deterministic-testing.py`](chapter-08-testing-debugging-and-observability/sn120-mock-models-and-deterministic-testing.py) — Mock Models and Deterministic Testing `python`
- [`chapter-08-testing-debugging-and-observability/sn121-logging-and-structured-observability.py`](chapter-08-testing-debugging-and-observability/sn121-logging-and-structured-observability.py) — Logging and Structured Observability `python`
- [`chapter-08-testing-debugging-and-observability/sn122-logging-and-structured-observability.py`](chapter-08-testing-debugging-and-observability/sn122-logging-and-structured-observability.py) — Logging and Structured Observability `python`
- [`chapter-08-testing-debugging-and-observability/sn123-tracing-and-distributed-debugging.py`](chapter-08-testing-debugging-and-observability/sn123-tracing-and-distributed-debugging.py) — Tracing and Distributed Debugging `python`
- [`chapter-08-testing-debugging-and-observability/sn124-common-pitfalls-and-how-to-avoid-them.py`](chapter-08-testing-debugging-and-observability/sn124-common-pitfalls-and-how-to-avoid-them.py) — Common Pitfalls and How to Avoid Them `python`
- [`chapter-08-testing-debugging-and-observability/sn125-common-pitfalls-and-how-to-avoid-them.py`](chapter-08-testing-debugging-and-observability/sn125-common-pitfalls-and-how-to-avoid-them.py) — Common Pitfalls and How to Avoid Them `python`
- [`chapter-08-testing-debugging-and-observability/sn126-common-pitfalls-and-how-to-avoid-them.py`](chapter-08-testing-debugging-and-observability/sn126-common-pitfalls-and-how-to-avoid-them.py) — Common Pitfalls and How to Avoid Them `python`

## Chapter 9: Performance Optimization and Scaling

- [`chapter-09-performance-optimization-and-scaling/sn127-caching-strategies-for-llm-calls.py`](chapter-09-performance-optimization-and-scaling/sn127-caching-strategies-for-llm-calls.py) — Caching Strategies for LLM Calls `python`
- [`chapter-09-performance-optimization-and-scaling/sn128-caching-strategies-for-llm-calls.py`](chapter-09-performance-optimization-and-scaling/sn128-caching-strategies-for-llm-calls.py) — Caching Strategies for LLM Calls `python`
- [`chapter-09-performance-optimization-and-scaling/sn129-caching-strategies-for-llm-calls.py`](chapter-09-performance-optimization-and-scaling/sn129-caching-strategies-for-llm-calls.py) — Caching Strategies for LLM Calls `python`
- [`chapter-09-performance-optimization-and-scaling/sn130-batching-and-parallelism.py`](chapter-09-performance-optimization-and-scaling/sn130-batching-and-parallelism.py) — Batching and Parallelism `python`
- [`chapter-09-performance-optimization-and-scaling/sn131-batching-and-parallelism.py`](chapter-09-performance-optimization-and-scaling/sn131-batching-and-parallelism.py) — Batching and Parallelism `python`
- [`chapter-09-performance-optimization-and-scaling/sn132-batching-and-parallelism.py`](chapter-09-performance-optimization-and-scaling/sn132-batching-and-parallelism.py) — Batching and Parallelism `python`
- [`chapter-09-performance-optimization-and-scaling/sn133-batching-and-parallelism.py`](chapter-09-performance-optimization-and-scaling/sn133-batching-and-parallelism.py) — Batching and Parallelism `python`
- [`chapter-09-performance-optimization-and-scaling/sn134-rate-limiting-and-retry-logic.sh`](chapter-09-performance-optimization-and-scaling/sn134-rate-limiting-and-retry-logic.sh) — Rate Limiting and Retry Logic `bash`
- [`chapter-09-performance-optimization-and-scaling/sn135-rate-limiting-and-retry-logic.py`](chapter-09-performance-optimization-and-scaling/sn135-rate-limiting-and-retry-logic.py) — Rate Limiting and Retry Logic `python`
- [`chapter-09-performance-optimization-and-scaling/sn136-rate-limiting-and-retry-logic.py`](chapter-09-performance-optimization-and-scaling/sn136-rate-limiting-and-retry-logic.py) — Rate Limiting and Retry Logic `python`
- [`chapter-09-performance-optimization-and-scaling/sn137-rate-limiting-and-retry-logic.py`](chapter-09-performance-optimization-and-scaling/sn137-rate-limiting-and-retry-logic.py) — Rate Limiting and Retry Logic `python`
- [`chapter-09-performance-optimization-and-scaling/sn138-cost-optimization-techniques.py`](chapter-09-performance-optimization-and-scaling/sn138-cost-optimization-techniques.py) — Cost Optimization Techniques `python`
- [`chapter-09-performance-optimization-and-scaling/sn139-cost-optimization-techniques.py`](chapter-09-performance-optimization-and-scaling/sn139-cost-optimization-techniques.py) — Cost Optimization Techniques `python`
- [`chapter-09-performance-optimization-and-scaling/sn140-cost-optimization-techniques.py`](chapter-09-performance-optimization-and-scaling/sn140-cost-optimization-techniques.py) — Cost Optimization Techniques `python`
- [`chapter-09-performance-optimization-and-scaling/sn141-cost-optimization-techniques.py`](chapter-09-performance-optimization-and-scaling/sn141-cost-optimization-techniques.py) — Cost Optimization Techniques `python`
- [`chapter-09-performance-optimization-and-scaling/sn142-cost-optimization-techniques.py`](chapter-09-performance-optimization-and-scaling/sn142-cost-optimization-techniques.py) — Cost Optimization Techniques `python`
- [`chapter-09-performance-optimization-and-scaling/sn143-scaling-patterns.py`](chapter-09-performance-optimization-and-scaling/sn143-scaling-patterns.py) — Scaling Patterns `python`
- [`chapter-09-performance-optimization-and-scaling/sn144-scaling-patterns.py`](chapter-09-performance-optimization-and-scaling/sn144-scaling-patterns.py) — Scaling Patterns `python`
- [`chapter-09-performance-optimization-and-scaling/sn145-scaling-patterns.py`](chapter-09-performance-optimization-and-scaling/sn145-scaling-patterns.py) — Scaling Patterns `python`

## Chapter 10: Security, Safety and Guardrails

- [`chapter-10-security-safety-and-guardrails/sn146-input-validation-and-sanitization.py`](chapter-10-security-safety-and-guardrails/sn146-input-validation-and-sanitization.py) — Input Validation and Sanitization `python`
- [`chapter-10-security-safety-and-guardrails/sn147-input-validation-and-sanitization.py`](chapter-10-security-safety-and-guardrails/sn147-input-validation-and-sanitization.py) — Input Validation and Sanitization `python`
- [`chapter-10-security-safety-and-guardrails/sn148-input-validation-and-sanitization.py`](chapter-10-security-safety-and-guardrails/sn148-input-validation-and-sanitization.py) — Input Validation and Sanitization `python`
- [`chapter-10-security-safety-and-guardrails/sn149-prompt-injection-defenses.py`](chapter-10-security-safety-and-guardrails/sn149-prompt-injection-defenses.py) — Prompt Injection Defenses `python`
- [`chapter-10-security-safety-and-guardrails/sn150-prompt-injection-defenses.py`](chapter-10-security-safety-and-guardrails/sn150-prompt-injection-defenses.py) — Prompt Injection Defenses `python`
- [`chapter-10-security-safety-and-guardrails/sn151-prompt-injection-defenses.py`](chapter-10-security-safety-and-guardrails/sn151-prompt-injection-defenses.py) — Prompt Injection Defenses `python`
- [`chapter-10-security-safety-and-guardrails/sn152-output-filtering-and-content-safety.py`](chapter-10-security-safety-and-guardrails/sn152-output-filtering-and-content-safety.py) — Output Filtering and Content Safety `python`
- [`chapter-10-security-safety-and-guardrails/sn153-output-filtering-and-content-safety.py`](chapter-10-security-safety-and-guardrails/sn153-output-filtering-and-content-safety.py) — Output Filtering and Content Safety `python`
- [`chapter-10-security-safety-and-guardrails/sn154-output-filtering-and-content-safety.py`](chapter-10-security-safety-and-guardrails/sn154-output-filtering-and-content-safety.py) — Output Filtering and Content Safety `python`
- [`chapter-10-security-safety-and-guardrails/sn155-access-control-and-authentication.py`](chapter-10-security-safety-and-guardrails/sn155-access-control-and-authentication.py) — Access Control and Authentication `python`
- [`chapter-10-security-safety-and-guardrails/sn156-access-control-and-authentication.py`](chapter-10-security-safety-and-guardrails/sn156-access-control-and-authentication.py) — Access Control and Authentication `python`
- [`chapter-10-security-safety-and-guardrails/sn157-compliance-and-audit-trails.py`](chapter-10-security-safety-and-guardrails/sn157-compliance-and-audit-trails.py) — Compliance and Audit Trails `python`
- [`chapter-10-security-safety-and-guardrails/sn158-compliance-and-audit-trails.py`](chapter-10-security-safety-and-guardrails/sn158-compliance-and-audit-trails.py) — Compliance and Audit Trails `python`
- [`chapter-10-security-safety-and-guardrails/sn159-compliance-and-audit-trails.py`](chapter-10-security-safety-and-guardrails/sn159-compliance-and-audit-trails.py) — Compliance and Audit Trails `python`
- [`chapter-10-security-safety-and-guardrails/sn160-guardrail-packages.py`](chapter-10-security-safety-and-guardrails/sn160-guardrail-packages.py) — Guardrail Packages `python`

## Chapter 11: Deployment, Monitoring and Production Patterns

- [`chapter-11-deployment-monitoring-and-production-patterns/sn161-production-deployment-architectures.py`](chapter-11-deployment-monitoring-and-production-patterns/sn161-production-deployment-architectures.py) — Production Deployment Architectures `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn162-production-deployment-architectures.dockerfile`](chapter-11-deployment-monitoring-and-production-patterns/sn162-production-deployment-architectures.dockerfile) — Production Deployment Architectures `dockerfile`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn163-production-deployment-architectures.py`](chapter-11-deployment-monitoring-and-production-patterns/sn163-production-deployment-architectures.py) — Production Deployment Architectures `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn164-monitoring-dashboards-and-metrics.py`](chapter-11-deployment-monitoring-and-production-patterns/sn164-monitoring-dashboards-and-metrics.py) — Monitoring Dashboards and Metrics `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn165-monitoring-dashboards-and-metrics.py`](chapter-11-deployment-monitoring-and-production-patterns/sn165-monitoring-dashboards-and-metrics.py) — Monitoring Dashboards and Metrics `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn166-monitoring-dashboards-and-metrics.py`](chapter-11-deployment-monitoring-and-production-patterns/sn166-monitoring-dashboards-and-metrics.py) — Monitoring Dashboards and Metrics `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn167-alerting-and-incident-response.py`](chapter-11-deployment-monitoring-and-production-patterns/sn167-alerting-and-incident-response.py) — Alerting and Incident Response `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn168-alerting-and-incident-response.py`](chapter-11-deployment-monitoring-and-production-patterns/sn168-alerting-and-incident-response.py) — Alerting and Incident Response `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn169-alerting-and-incident-response.py`](chapter-11-deployment-monitoring-and-production-patterns/sn169-alerting-and-incident-response.py) — Alerting and Incident Response `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn170-cicd-pipelines-for-ai-applications.yaml`](chapter-11-deployment-monitoring-and-production-patterns/sn170-cicd-pipelines-for-ai-applications.yaml) — CI/CD Pipelines for AI Applications `yaml`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn171-cicd-pipelines-for-ai-applications.py`](chapter-11-deployment-monitoring-and-production-patterns/sn171-cicd-pipelines-for-ai-applications.py) — CI/CD Pipelines for AI Applications `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn172-cicd-pipelines-for-ai-applications.py`](chapter-11-deployment-monitoring-and-production-patterns/sn172-cicd-pipelines-for-ai-applications.py) — CI/CD Pipelines for AI Applications `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn173-cicd-pipelines-for-ai-applications.py`](chapter-11-deployment-monitoring-and-production-patterns/sn173-cicd-pipelines-for-ai-applications.py) — CI/CD Pipelines for AI Applications `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn174-ab-testing-and-canary-deployments.py`](chapter-11-deployment-monitoring-and-production-patterns/sn174-ab-testing-and-canary-deployments.py) — A/B Testing and Canary Deployments `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn175-web-chat-ui-and-interactive-applications.py`](chapter-11-deployment-monitoring-and-production-patterns/sn175-web-chat-ui-and-interactive-applications.py) — Web Chat UI and Interactive Applications `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn176-web-chat-ui-and-interactive-applications.py`](chapter-11-deployment-monitoring-and-production-patterns/sn176-web-chat-ui-and-interactive-applications.py) — Web Chat UI and Interactive Applications `python`
- [`chapter-11-deployment-monitoring-and-production-patterns/sn177-web-chat-ui-and-interactive-applications.sh`](chapter-11-deployment-monitoring-and-production-patterns/sn177-web-chat-ui-and-interactive-applications.sh) — Web Chat UI and Interactive Applications `bash`

## Chapter 12: Real-World Case Studies and Future Directions

- [`chapter-12-real-world-case-studies-and-future-directions/sn178-case-study-customer-support-automation.py`](chapter-12-real-world-case-studies-and-future-directions/sn178-case-study-customer-support-automation.py) — Case Study: Customer Support Automation `python`
- [`chapter-12-real-world-case-studies-and-future-directions/sn179-case-study-data-analysis-and-reporting-agent.py`](chapter-12-real-world-case-studies-and-future-directions/sn179-case-study-data-analysis-and-reporting-agent.py) — Case Study: Data Analysis and Reporting Agent `python`
- [`chapter-12-real-world-case-studies-and-future-directions/sn180-case-study-multi-agent-research-system.py`](chapter-12-real-world-case-studies-and-future-directions/sn180-case-study-multi-agent-research-system.py) — Case Study: Multi-Agent Research System `python`
- [`chapter-12-real-world-case-studies-and-future-directions/sn181-emerging-patterns-and-best-practices.py`](chapter-12-real-world-case-studies-and-future-directions/sn181-emerging-patterns-and-best-practices.py) — Emerging Patterns and Best Practices `python`
- [`chapter-12-real-world-case-studies-and-future-directions/sn182-emerging-patterns-and-best-practices.py`](chapter-12-real-world-case-studies-and-future-directions/sn182-emerging-patterns-and-best-practices.py) — Emerging Patterns and Best Practices `python`
- [`chapter-12-real-world-case-studies-and-future-directions/sn183-emerging-patterns-and-best-practices.py`](chapter-12-real-world-case-studies-and-future-directions/sn183-emerging-patterns-and-best-practices.py) — Emerging Patterns and Best Practices `python`
- [`chapter-12-real-world-case-studies-and-future-directions/sn184-emerging-patterns-and-best-practices.py`](chapter-12-real-world-case-studies-and-future-directions/sn184-emerging-patterns-and-best-practices.py) — Emerging Patterns and Best Practices `python`

## Chapter 13: RAG and Knowledge Integration

- [`chapter-13-rag-and-knowledge-integration/sn185-the-rag-pipeline-four-stages.mmd`](chapter-13-rag-and-knowledge-integration/sn185-the-rag-pipeline-four-stages.mmd) — The RAG Pipeline: Four Stages `mermaid`
- [`chapter-13-rag-and-knowledge-integration/sn186-installation.sh`](chapter-13-rag-and-knowledge-integration/sn186-installation.sh) — Installation `bash`
- [`chapter-13-rag-and-knowledge-integration/sn187-basic-usage.py`](chapter-13-rag-and-knowledge-integration/sn187-basic-usage.py) — Basic Usage `python`
- [`chapter-13-rag-and-knowledge-integration/sn188-embedding-for-queries.py`](chapter-13-rag-and-knowledge-integration/sn188-embedding-for-queries.py) — Embedding for Queries `python`
- [`chapter-13-rag-and-knowledge-integration/sn189-fixed-size-chunking.sh`](chapter-13-rag-and-knowledge-integration/sn189-fixed-size-chunking.sh) — Fixed-Size Chunking `bash`
- [`chapter-13-rag-and-knowledge-integration/sn190-fixed-size-chunking.py`](chapter-13-rag-and-knowledge-integration/sn190-fixed-size-chunking.py) — Fixed-Size Chunking `python`
- [`chapter-13-rag-and-knowledge-integration/sn191-fixed-size-chunking.txt`](chapter-13-rag-and-knowledge-integration/sn191-fixed-size-chunking.txt) — Fixed-Size Chunking `text`
- [`chapter-13-rag-and-knowledge-integration/sn192-semantic-chunking.py`](chapter-13-rag-and-knowledge-integration/sn192-semantic-chunking.py) — Semantic Chunking `python`
- [`chapter-13-rag-and-knowledge-integration/sn193-pgvector-example-with-pydanticai.py`](chapter-13-rag-and-knowledge-integration/sn193-pgvector-example-with-pydanticai.py) — pgvector Example with PydanticAI `python`
- [`chapter-13-rag-and-knowledge-integration/sn194-pgvector-example-with-pydanticai.py`](chapter-13-rag-and-knowledge-integration/sn194-pgvector-example-with-pydanticai.py) — pgvector Example with PydanticAI `python`
- [`chapter-13-rag-and-knowledge-integration/sn195-pgvector-example-with-pydanticai.py`](chapter-13-rag-and-knowledge-integration/sn195-pgvector-example-with-pydanticai.py) — pgvector Example with PydanticAI `python`
- [`chapter-13-rag-and-knowledge-integration/sn196-building-a-rag-agent-with-pydanticai.py`](chapter-13-rag-and-knowledge-integration/sn196-building-a-rag-agent-with-pydanticai.py) — Building a RAG Agent with PydanticAI `python`
- [`chapter-13-rag-and-knowledge-integration/sn197-hybrid-search.py`](chapter-13-rag-and-knowledge-integration/sn197-hybrid-search.py) — Hybrid Search `python`
- [`chapter-13-rag-and-knowledge-integration/sn198-re-ranking.py`](chapter-13-rag-and-knowledge-integration/sn198-re-ranking.py) — Re-Ranking `python`
- [`chapter-13-rag-and-knowledge-integration/sn199-agentic-rag.py`](chapter-13-rag-and-knowledge-integration/sn199-agentic-rag.py) — Agentic RAG `python`
- [`chapter-13-rag-and-knowledge-integration/sn200-structured-output-for-citations.py`](chapter-13-rag-and-knowledge-integration/sn200-structured-output-for-citations.py) — Structured Output for Citations `python`

## Chapter 14: Multimodal AI Agents

- [`chapter-14-multimodal-ai-agents/sn201-pydanticais-multimodal-input-types.py`](chapter-14-multimodal-ai-agents/sn201-pydanticais-multimodal-input-types.py) — PydanticAI's Multimodal Input Types `python`
- [`chapter-14-multimodal-ai-agents/sn202-pydanticais-multimodal-input-types.py`](chapter-14-multimodal-ai-agents/sn202-pydanticais-multimodal-input-types.py) — PydanticAI's Multimodal Input Types `python`
- [`chapter-14-multimodal-ai-agents/sn203-image-input-vision-agents.py`](chapter-14-multimodal-ai-agents/sn203-image-input-vision-agents.py) — Image Input: Vision Agents `python`
- [`chapter-14-multimodal-ai-agents/sn204-document-processing.py`](chapter-14-multimodal-ai-agents/sn204-document-processing.py) — Document Processing `python`
- [`chapter-14-multimodal-ai-agents/sn205-audio-input-voice-agents.py`](chapter-14-multimodal-ai-agents/sn205-audio-input-voice-agents.py) — Audio Input: Voice Agents `python`
- [`chapter-14-multimodal-ai-agents/sn206-image-generation.py`](chapter-14-multimodal-ai-agents/sn206-image-generation.py) — Image Generation `python`
- [`chapter-14-multimodal-ai-agents/sn207-image-generation.py`](chapter-14-multimodal-ai-agents/sn207-image-generation.py) — Image Generation `python`
- [`chapter-14-multimodal-ai-agents/sn208-image-generation.py`](chapter-14-multimodal-ai-agents/sn208-image-generation.py) — Image Generation `python`
- [`chapter-14-multimodal-ai-agents/sn209-image-generation.py`](chapter-14-multimodal-ai-agents/sn209-image-generation.py) — Image Generation `python`
- [`chapter-14-multimodal-ai-agents/sn210-combining-modalities.py`](chapter-14-multimodal-ai-agents/sn210-combining-modalities.py) — Combining Modalities `python`

## Chapter 15: Agent Evaluation and Continuous Improvement

- [`chapter-15-agent-evaluation-and-continuous-improvement/sn211-installation.sh`](chapter-15-agent-evaluation-and-continuous-improvement/sn211-installation.sh) — Installation `bash`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn212-building-a-test-dataset.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn212-building-a-test-dataset.py) — Building a Test Dataset `python`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn213-evaluating-an-agent.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn213-evaluating-an-agent.py) — Evaluating an Agent `python`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn214-exact-match.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn214-exact-match.py) — Exact Match `python`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn215-semantic-similarity.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn215-semantic-similarity.py) — Semantic Similarity `python`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn216-llm-as-judge.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn216-llm-as-judge.py) — LLM-as-Judge `python`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn217-custom-evaluators.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn217-custom-evaluators.py) — Custom Evaluators `python`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn218-ab-testing-prompts-and-models.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn218-ab-testing-prompts-and-models.py) — A/B Testing Prompts and Models `python`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn219-model-comparison.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn219-model-comparison.py) — Model Comparison `python`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn220-structured-output-evaluation.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn220-structured-output-evaluation.py) — Structured Output Evaluation `python`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn221-regression-testing.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn221-regression-testing.py) — Regression Testing `python`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn222-continuous-evaluation-in-production.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn222-continuous-evaluation-in-production.py) — Continuous Evaluation in Production `python`
- [`chapter-15-agent-evaluation-and-continuous-improvement/sn223-logfire-integration-for-evaluation-reports.py`](chapter-15-agent-evaluation-and-continuous-improvement/sn223-logfire-integration-for-evaluation-reports.py) — Logfire Integration for Evaluation Reports `python`

## Chapter 16: Real-Time Voice Conversations with PydanticAI

- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn224-installation-and-quick-start.sh`](chapter-16-real-time-voice-conversations-with-pydanticai/sn224-installation-and-quick-start.sh) — Installation and Quick Start `bash`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn225-installation-and-quick-start.py`](chapter-16-real-time-voice-conversations-with-pydanticai/sn225-installation-and-quick-start.py) — Installation and Quick Start `python`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn226-step-by-step-walkthrough-building-a-production-voice-agent.py`](chapter-16-real-time-voice-conversations-with-pydanticai/sn226-step-by-step-walkthrough-building-a-production-voice-agent.py) — Step-by-Step Walkthrough: Building a Production Voice Agent `python`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn227-step-by-step-walkthrough-building-a-production-voice-agent.py`](chapter-16-real-time-voice-conversations-with-pydanticai/sn227-step-by-step-walkthrough-building-a-production-voice-agent.py) — Step-by-Step Walkthrough: Building a Production Voice Agent `python`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn228-step-by-step-walkthrough-building-a-production-voice-agent.py`](chapter-16-real-time-voice-conversations-with-pydanticai/sn228-step-by-step-walkthrough-building-a-production-voice-agent.py) — Step-by-Step Walkthrough: Building a Production Voice Agent `python`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn229-step-by-step-walkthrough-building-a-production-voice-agent.py`](chapter-16-real-time-voice-conversations-with-pydanticai/sn229-step-by-step-walkthrough-building-a-production-voice-agent.py) — Step-by-Step Walkthrough: Building a Production Voice Agent `python`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn230-step-by-step-walkthrough-building-a-production-voice-agent.py`](chapter-16-real-time-voice-conversations-with-pydanticai/sn230-step-by-step-walkthrough-building-a-production-voice-agent.py) — Step-by-Step Walkthrough: Building a Production Voice Agent `python`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn231-step-by-step-walkthrough-building-a-production-voice-agent.py`](chapter-16-real-time-voice-conversations-with-pydanticai/sn231-step-by-step-walkthrough-building-a-production-voice-agent.py) — Step-by-Step Walkthrough: Building a Production Voice Agent `python`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn232-step-by-step-walkthrough-building-a-production-voice-agent.py`](chapter-16-real-time-voice-conversations-with-pydanticai/sn232-step-by-step-walkthrough-building-a-production-voice-agent.py) — Step-by-Step Walkthrough: Building a Production Voice Agent `python`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn233-real-time-deployment-patterns.sh`](chapter-16-real-time-voice-conversations-with-pydanticai/sn233-real-time-deployment-patterns.sh) — Real-Time Deployment Patterns `bash`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn234-real-time-deployment-patterns.py`](chapter-16-real-time-voice-conversations-with-pydanticai/sn234-real-time-deployment-patterns.py) — Real-Time Deployment Patterns `python`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn235-real-time-deployment-patterns.sh`](chapter-16-real-time-voice-conversations-with-pydanticai/sn235-real-time-deployment-patterns.sh) — Real-Time Deployment Patterns `bash`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn236-real-time-deployment-patterns.js`](chapter-16-real-time-voice-conversations-with-pydanticai/sn236-real-time-deployment-patterns.js) — Real-Time Deployment Patterns `javascript`
- [`chapter-16-real-time-voice-conversations-with-pydanticai/sn237-real-time-deployment-patterns.py`](chapter-16-real-time-voice-conversations-with-pydanticai/sn237-real-time-deployment-patterns.py) — Real-Time Deployment Patterns `python`

## Chapter 17: Agent Memory and Long-Term State

- [`chapter-17-agent-memory-and-long-term-state/sn238-short-term-memory-conversation-history.py`](chapter-17-agent-memory-and-long-term-state/sn238-short-term-memory-conversation-history.py) — Short-Term Memory: Conversation History `python`
- [`chapter-17-agent-memory-and-long-term-state/sn239-short-term-memory-conversation-history.py`](chapter-17-agent-memory-and-long-term-state/sn239-short-term-memory-conversation-history.py) — Short-Term Memory: Conversation History `python`
- [`chapter-17-agent-memory-and-long-term-state/sn240-step-by-step-walkthrough-sqlite-message-persistence.py`](chapter-17-agent-memory-and-long-term-state/sn240-step-by-step-walkthrough-sqlite-message-persistence.py) — Step-by-Step Walkthrough: SQLite Message Persistence `python`
- [`chapter-17-agent-memory-and-long-term-state/sn241-step-by-step-walkthrough-sqlite-message-persistence.py`](chapter-17-agent-memory-and-long-term-state/sn241-step-by-step-walkthrough-sqlite-message-persistence.py) — Step-by-Step Walkthrough: SQLite Message Persistence `python`
- [`chapter-17-agent-memory-and-long-term-state/sn242-step-by-step-walkthrough-sqlite-message-persistence.py`](chapter-17-agent-memory-and-long-term-state/sn242-step-by-step-walkthrough-sqlite-message-persistence.py) — Step-by-Step Walkthrough: SQLite Message Persistence `python`
- [`chapter-17-agent-memory-and-long-term-state/sn243-using-steppersistence-for-less-boilerplate.py`](chapter-17-agent-memory-and-long-term-state/sn243-using-steppersistence-for-less-boilerplate.py) — Using StepPersistence for Less Boilerplate `python`
- [`chapter-17-agent-memory-and-long-term-state/sn244-step-by-step-walkthrough-semantic-memory-with-hindsight.py`](chapter-17-agent-memory-and-long-term-state/sn244-step-by-step-walkthrough-semantic-memory-with-hindsight.py) — Step-by-Step Walkthrough: Semantic Memory with Hindsight `python`
- [`chapter-17-agent-memory-and-long-term-state/sn245-step-by-step-walkthrough-semantic-memory-with-hindsight.py`](chapter-17-agent-memory-and-long-term-state/sn245-step-by-step-walkthrough-semantic-memory-with-hindsight.py) — Step-by-Step Walkthrough: Semantic Memory with Hindsight `python`
- [`chapter-17-agent-memory-and-long-term-state/sn246-step-by-step-walkthrough-semantic-memory-with-hindsight.py`](chapter-17-agent-memory-and-long-term-state/sn246-step-by-step-walkthrough-semantic-memory-with-hindsight.py) — Step-by-Step Walkthrough: Semantic Memory with Hindsight `python`
- [`chapter-17-agent-memory-and-long-term-state/sn247-conversation-summarization.py`](chapter-17-agent-memory-and-long-term-state/sn247-conversation-summarization.py) — Conversation Summarization `python`

## Chapter 18: Advanced Multi-Agent Architecture Patterns

- [`chapter-18-advanced-multi-agent-architecture-patterns/sn248-step-by-step-walkthrough-building-a-router.py`](chapter-18-advanced-multi-agent-architecture-patterns/sn248-step-by-step-walkthrough-building-a-router.py) — Step-by-Step Walkthrough: Building a Router `python`
- [`chapter-18-advanced-multi-agent-architecture-patterns/sn249-step-by-step-walkthrough-building-a-router.py`](chapter-18-advanced-multi-agent-architecture-patterns/sn249-step-by-step-walkthrough-building-a-router.py) — Step-by-Step Walkthrough: Building a Router `python`
- [`chapter-18-advanced-multi-agent-architecture-patterns/sn250-step-by-step-walkthrough-building-a-router.py`](chapter-18-advanced-multi-agent-architecture-patterns/sn250-step-by-step-walkthrough-building-a-router.py) — Step-by-Step Walkthrough: Building a Router `python`
- [`chapter-18-advanced-multi-agent-architecture-patterns/sn251-step-by-step-walkthrough-building-a-router.py`](chapter-18-advanced-multi-agent-architecture-patterns/sn251-step-by-step-walkthrough-building-a-router.py) — Step-by-Step Walkthrough: Building a Router `python`
- [`chapter-18-advanced-multi-agent-architecture-patterns/sn252-step-by-step-walkthrough-building-a-supervisor.py`](chapter-18-advanced-multi-agent-architecture-patterns/sn252-step-by-step-walkthrough-building-a-supervisor.py) — Step-by-Step Walkthrough: Building a Supervisor `python`
- [`chapter-18-advanced-multi-agent-architecture-patterns/sn253-step-by-step-walkthrough-building-a-supervisor.py`](chapter-18-advanced-multi-agent-architecture-patterns/sn253-step-by-step-walkthrough-building-a-supervisor.py) — Step-by-Step Walkthrough: Building a Supervisor `python`
- [`chapter-18-advanced-multi-agent-architecture-patterns/sn254-the-swarm-pattern.py`](chapter-18-advanced-multi-agent-architecture-patterns/sn254-the-swarm-pattern.py) — The Swarm Pattern `python`
- [`chapter-18-advanced-multi-agent-architecture-patterns/sn255-the-hierarchical-pattern.mmd`](chapter-18-advanced-multi-agent-architecture-patterns/sn255-the-hierarchical-pattern.mmd) — The Hierarchical Pattern `mermaid`
- [`chapter-18-advanced-multi-agent-architecture-patterns/sn256-the-hierarchical-pattern.py`](chapter-18-advanced-multi-agent-architecture-patterns/sn256-the-hierarchical-pattern.py) — The Hierarchical Pattern `python`
