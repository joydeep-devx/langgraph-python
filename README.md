# LangGraph with Python

A hands-on learning repository dedicated to **LangGraph and agentic AI development with Python**. This repository contains topic-wise Jupyter notebooks, code experiments, and mini-projects to understand how to build stateful AI workflows and intelligent agents.

## What is LangGraph?

**LangGraph** is an open-source framework for building, orchestrating, and managing stateful, multi-step AI applications and agents. It allows developers to define AI applications as graphs consisting of nodes (processing steps) and edges (connections that determine execution flow).

Unlike simple linear chains, LangGraph supports cycles, conditional routing, persistent state, memory, human-in-the-loop interactions, and complex agent workflows. This makes it suitable for building AI systems that need to make decisions, use tools, iterate, and maintain context across multiple steps.

### Use Cases

- **AI Agents:** Build agents that reason, use tools, and perform multi-step tasks.
- **Multi-Agent Systems:** Create systems where multiple specialized agents collaborate.
- **RAG Applications:** Build advanced retrieval pipelines with conditional logic and iterative retrieval.
- **AI Workflows:** Orchestrate sequential, parallel, branching, and looping processes.
- **Human-in-the-Loop Systems:** Add human approval, review, or intervention to AI workflows.
- **Stateful AI Applications:** Maintain state and context across multiple interactions.
- **Research & Automation:** Build AI systems capable of research, analysis, and task execution.

## LangGraph vs LangChain

LangChain and LangGraph are complementary technologies within the LangChain ecosystem, but they solve different problems.

| Aspect             | LangChain                                                  | LangGraph                                                 |
| ------------------ | ---------------------------------------------------------- | --------------------------------------------------------- |
| Primary purpose    | Develop applications powered by LLMs                       | Orchestrate stateful workflows and agents                 |
| Core abstraction   | Components, models, tools, chains, agents                  | Graphs, state, nodes, edges                               |
| Workflow           | Generally straightforward pipelines or agent abstractions  | Flexible graph-based execution                            |
| Execution flow     | Sequential or agent-driven                                 | Sequential, branching, looping, parallel                  |
| State management   | Components and agent abstractions manage context as needed | Explicit graph state management                           |
| Cycles & loops     | Possible through agent abstractions                        | Native graph structure supports cycles                    |
| Persistence        | Depends on the integration or component                    | Built-in checkpointing capabilities                       |
| Human intervention | Supported through integrations and application logic       | First-class interrupt/resume patterns                     |
| Best suited for    | LLM integrations, chains, RAG, tool usage                  | Complex agents, controlled workflows, multi-agent systems |

### When to use what?

| Use LangChain when...                                            | Use LangGraph when...                                        |
| ---------------------------------------------------------------- | ------------------------------------------------------------ |
| You need to integrate an LLM into an application                 | You need to manage complex multi-step execution              |
| You want to build a simple RAG pipeline                          | Your workflow needs conditional branches or loops            |
| You need prompt templates, model integrations, or output parsing | Your agent needs state and persistence                       |
| You want a straightforward chain or simpler agent abstraction    | You need control over agent execution and tool cycles        |
| You need reusable LLM components                                 | You need human approval, resumability, or coordinated agents |

> **In short:** LangChain provides building blocks for LLM applications, while LangGraph provides a framework to orchestrate complex, stateful AI workflows and agents. They can be used together.

## Learning Roadmap

The following directory contains the topics I plan to cover as I progress through LangGraph.

| Folder                                              | Topics                                                         |
| --------------------------------------------------- | -------------------------------------------------------------- |
| [01-Fundamentals](./01_Fundamentals/)               | Graphs, state, nodes, edges, conditional edges, compilation    |
| [02-Workflows](./02_Workflows/)                     | Sequential, parallel, routing, and loop workflows              |
| [03-Memory](./03_Memory/)                           | Checkpointing, short-term memory, long-term memory             |
| [04-Observability](./04_Observability/)             | Tool calling, ReAct, agent loops, tool execution               |
| [05-Agents](./05_Agents/)                           | Tool calling, ReAct, agent loops, tool execution               |
| [06-Human-in-the-Loop](./06_Human_in_the_Loop/)     | Interrupts, human feedback, approval workflows                 |
| [07-Multi-Agent Systems](./07_Multi_Agent_Systems/) | Multi-agent architectures, supervisor, collaboration, handoffs |
| [08-Advanced](./08_Advanced/)                       | Subgraphs, streaming, persistence, advanced patterns           |
| [Mini-Projects](./mini_projects/)                   | Hands-on projects applying the concepts learned                |

## Tech Stack

- **Python**
- **LangGraph**
- **LangChain**
- **Jupyter Notebook**
- **Google Gemini**

## Repository Goal

The goal of this repository is to develop a practical understanding of LangGraph — from its fundamental graph concepts to advanced agent architectures — through experimentation, implementation, and hands-on learning rather than theory alone.

_Learning, building, and exploring Agentic AI with LangGraph._
