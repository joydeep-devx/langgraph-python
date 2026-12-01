# LangGraph Fundamentals

This document covers the foundational concepts of LLM workflows and LangGraph, following the learning sequence of the referenced tutorial.


## 1. LLM Workflows

LLM workflows are step-by-step processes in which multiple components are orchestrated to accomplish a task. Instead of relying on a single LLM call, a complex task is divided into smaller steps, each responsible for a specific operation.

Each step may involve an LLM, a tool, code, data retrieval, or decision-making logic.

### Characteristics

- Tasks are divided into smaller steps.
- Each step performs a distinct responsibility.
- Steps can be connected in different execution patterns.
- The output of one step can become the input to another.
- Complex behavior can be achieved by combining multiple workflow patterns.

### Common LLM Workflow Patterns

| Pattern | Description |
|---|---|
| Prompt Chaining | Multiple LLM calls connected sequentially |
| Routing | Directing input to an appropriate path based on classification or decision |
| Parallelization | Executing independent tasks simultaneously |
| Orchestrator-Workers | A central component distributes tasks to worker components |
| Evaluator-Optimizer | An output is evaluated and iteratively improved |


## 2. Prompt Chaining

Prompt chaining is a workflow pattern in which a task is divided into sequential steps, with each step usually involving a separate prompt or LLM call.

The output of one step is passed to the next step as its input.

### How it works

1. The initial input is provided.
2. The first LLM performs a specific task.
3. Its output is passed to the next step.
4. The next LLM processes the output.
5. The process continues until the final result is generated.

### Example: Generating an Article

**Input topic → Generate outline → Write article → Generate conclusion**

Each step focuses on one responsibility rather than asking the LLM to complete the entire task in one prompt.

### Use Cases

- Article generation
- Content summarization
- Translation followed by refinement
- Data extraction followed by analysis
- Multi-step content processing

### Advantages

- Easy to understand and implement.
- Each step has a clear responsibility.
- Easier to debug and evaluate individual steps.
- Provides more control over output quality.

### Limitation

Prompt chaining increases the number of execution steps, which can increase latency and cost. Errors in earlier steps may also affect later steps.


## 3. Routing

Routing is a workflow pattern where input is classified or analyzed to determine which processing path should handle it.

A routing component evaluates the input and selects an appropriate destination.

### How it works

1. Receive the input.
2. Analyze or classify it.
3. Determine the appropriate route.
4. Send it to the selected processing component.
5. Generate the result.

### Example: Customer Support System

A customer's query is classified into a category:

- **Billing** → Billing handler
- **Technical Issue** → Technical support handler
- **General Query** → General support handler

Each handler can have its own prompt, tools, or processing logic.

### Use Cases

- Intent classification
- Customer support systems
- Selecting specialized agents
- Model selection
- Task-specific processing pipelines

### Advantages

- Avoids running irrelevant processing steps.
- Enables specialization.
- Makes workflows modular.
- Improves control over how different inputs are handled.


## 4. Parallelization

Parallelization is a workflow pattern in which multiple independent tasks are executed simultaneously rather than sequentially.

It is useful when tasks don't depend on each other's outputs and can be performed independently.

### How it works

1. Receive the input.
2. Distribute it to multiple independent tasks.
3. Execute those tasks concurrently.
4. Collect their outputs.
5. Combine or process the results.

### Example: Analyzing a Product

A product description is sent simultaneously to:

- A sentiment analysis task
- A feature extraction task
- A pros-and-cons generation task

The results are then combined into a final report.

### Use Cases

- Multi-perspective analysis
- Independent document processing
- Multiple research queries
- Generating multiple content variations
- Parallel evaluation of outputs

### Advantages

- Reduces overall execution time when tasks can run concurrently.
- Enables multiple perspectives on the same input.
- Improves efficiency for independent operations.

### Limitation

Parallelization requires tasks to be sufficiently independent. Combining the results may require additional processing, and executing multiple LLM calls simultaneously can increase total API cost.


## 5. Orchestrator-Workers

Orchestrator-Workers is a workflow pattern in which a central component (the orchestrator) dynamically determines what tasks need to be performed and assigns them to specialized workers.

Unlike a fixed parallel workflow, the orchestrator can decide the number, type, and scope of tasks based on the input.

### Components

**Orchestrator**
- Analyzes the overall task.
- Determines the subtasks required.
- Assigns tasks to workers.
- Collects their results.
- Combines the outputs into a final result.

**Workers**
- Perform the tasks assigned to them.
- Focus on specific responsibilities.
- Return their results to the orchestrator.

### How it works

1. The user provides a complex task.
2. The orchestrator analyzes the task.
3. It breaks the task into smaller subtasks.
4. It assigns the subtasks to appropriate workers.
5. Workers execute their tasks, potentially in parallel.
6. The orchestrator collects and synthesizes the results.

### Example: Research Report

User requests a report about electric vehicles.

The orchestrator may dynamically assign:

- Worker 1 → Research battery technology
- Worker 2 → Research market trends
- Worker 3 → Research environmental impact
- Worker 4 → Research charging infrastructure

The orchestrator then combines the findings into one comprehensive report.

### Use Cases

- Complex research tasks
- Dynamic task decomposition
- Multi-agent systems
- Large document analysis
- Complex content generation

### Advantages

- Tasks can be determined dynamically.
- Workers can specialize.
- Independent subtasks can execute concurrently.
- Suitable for tasks whose requirements are not known in advance.

### Orchestrator-Workers vs Parallelization

| Parallelization | Orchestrator-Workers |
|---|---|
| Tasks are generally predefined | Tasks may be dynamically determined |
| Fixed branches | Dynamic task decomposition |
| Designed parallel steps execute together | Orchestrator decides what work is required |
| Suitable for known independent tasks | Suitable for complex, unpredictable tasks |


## 6. Evaluator-Optimizer

Evaluator-Optimizer is a workflow pattern in which one component generates an output and another evaluates it. Based on the evaluation, the output may be improved iteratively until it meets certain criteria.

It creates a feedback loop between generation and evaluation.

### Components

**Generator**
- Produces the initial output.
- Revises the output based on feedback.

**Evaluator**
- Reviews the generated output.
- Checks it against requirements or criteria.
- Provides feedback or determines whether it is acceptable.

### How it works

1. Generate an initial output.
2. Evaluate the output.
3. If it meets the requirements, finish.
4. If it fails, provide feedback to the generator.
5. Generate an improved version.
6. Repeat until accepted or a maximum iteration limit is reached.

### Example: Code Generation

- Generator → Writes code for a requested task.
- Evaluator → Checks correctness, requirements, and possible issues.
- Feedback → Identifies missing functionality or errors.
- Generator → Revises the code.
- Final output → Code accepted by the evaluation criteria.

### Use Cases

- Code generation and refinement
- Writing and editing
- Quality assurance
- Output validation
- Improving answers against specified criteria

### Advantages

- Iterative improvement.
- Feedback-driven refinement.
- Better control over output quality.
- Can catch problems before delivering the result.

### Limitation

Evaluation itself may be imperfect. The loop can become expensive or run indefinitely if termination criteria aren't defined.


## 7. Graphs, Nodes & Edges

A graph is a structure made up of nodes and edges that defines how different components are connected and how execution can move through a workflow.

LangGraph uses graphs to represent the execution structure of an application.

### Nodes

Nodes are the individual processing units of a graph.

A node can be a Python function performing a task such as:

- Calling an LLM
- Processing data
- Retrieving information
- Executing a tool
- Evaluating output
- Making a decision

Each node receives the current state and may return updates to it.

### Edges

Edges define the connections between nodes and determine where execution proceeds next.

Types of transitions include:

- Normal edges → Fixed transitions between nodes.
- Conditional edges → Transitions determined by a condition or routing logic.

### START and END

- `START` → Entry point of the graph.
- `END` → Terminal point of graph execution.

### Example

A simple workflow:

`START → Research → Summarize → END`

A conditional workflow:

`START → Classify → (Technical Support / Billing / General Support) → END`

A looping workflow:

`Generate → Evaluate → (Improve ↺ / Finish)`

Graphs can represent simple pipelines as well as complex workflows with branches, loops, and multiple execution paths.


## 8. State

State is the shared data structure that carries information throughout graph execution.

It allows nodes to access information generated by previous steps and update the information used by subsequent steps.

### Why State Is Needed

In a multi-step workflow, different nodes may need access to:

- The original user input
- Intermediate results
- Tool outputs
- Previous messages
- Decisions
- Generated content
- Execution information

State provides a shared place to store and manage this information.

### State Flow

1. The graph receives initial input.
2. The state is initialized.
3. A node reads the current state.
4. The node performs its task.
5. The node returns state updates.
6. The updates are applied.
7. The next node receives the updated state.

### Example

Consider a content-generation graph.

| Stage | State contents |
|---|---|
| Initial | Topic |
| After Research | Topic + Research |
| After Outline | Topic + Research + Outline |
| After Writing | Topic + Research + Outline + Draft |
| Final | Topic + Research + Outline + Draft + Final Article |

State allows the workflow to accumulate and share information as it progresses.


## 9. Reducers

Reducers define how updates to state fields are processed and combined with existing values.

When a node returns a state update, the reducer associated with a state field determines how that update is applied.

### Default Behavior

For a state field without a custom reducer, the new value generally replaces the previous value.

### Why Reducers Are Needed

Sometimes a workflow should accumulate information instead of overwriting it.

For example:

- Adding new messages to conversation history
- Collecting results from multiple workers
- Accumulating logs
- Combining outputs from parallel tasks

### Example Concept

Suppose a state field stores a list of research findings.

Existing state:

`["Finding 1"]`

New update:

`["Finding 2"]`

Without an append reducer, the existing value may be replaced by the new update.

With an append-style reducer, the values are combined:

`["Finding 1", "Finding 2"]`

Reducers allow developers to control how state evolves during graph execution.


## 10. LangGraph Execution Model

The execution model describes how a compiled graph runs, how nodes are scheduled, how state is updated, and how control moves through the graph.

### Execution Process

1. Define the graph's state schema.
2. Create the graph builder.
3. Add nodes.
4. Connect nodes using edges.
5. Define conditional routing if needed.
6. Compile the graph.
7. Provide initial input.
8. The graph executes its nodes according to the defined control flow.
9. State updates are applied as execution progresses.
10. Execution continues until the graph reaches a termination point or is interrupted.

### Important Concepts

- **Graph Construction:** Defining nodes and connections.
- **Compilation:** Preparing the graph for execution.
- **Execution:** Running nodes and following graph transitions.
- **State Updates:** Updating shared information during execution.
- **Routing:** Selecting the next execution path.
- **Termination:** Finishing execution when the graph reaches `END`.

Understanding the execution model helps explain how graph-based workflows behave and how complex agent systems can be controlled.


## 11. Quick Revision

| Concept | Key idea |
|---|---|
| LLM Workflows | Break complex tasks into steps |
| Prompt Chaining | Sequential LLM processing |
| Routing | Choose a path based on input or conditions |
| Parallelization | Execute independent tasks concurrently |
| Orchestrator-Workers | Dynamically divide work among specialized workers |
| Evaluator-Optimizer | Evaluate and iteratively improve outputs |
| Graph | Represents workflow structure and execution paths |
| Nodes | Perform individual processing tasks |
| Edges | Determine transitions between nodes |
| State | Shared information throughout graph execution |
| Reducers | Define how state updates are combined |
| Execution Model | How a compiled graph runs and manages flow |

## Installation & Setup

### Prerequisites

- Python
- pip
- Virtual environment

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install langgraph langchain langchain-google-genai python-dotenv ipykernel
```

### Dependencies

| Package | Description |
|---|---|
| `langgraph` | Framework for building stateful graph-based workflows and agents |
| `langchain` | Framework providing LLM components, integrations, and tools |
| `langchain-google-genai` | Google Gemini integration for LangChain |
| `python-dotenv` | Loads environment variables from `.env` files |
| `ipykernel` | Enables Jupyter notebooks to use the project virtual environment |

### Environment Variables

Create a `.env` file in the repository root to store API keys and other environment variables.

```env
GOOGLE_API_KEY=your_api_key_here
```

**Important:** Never commit your `.env` file or expose API keys publicly.


