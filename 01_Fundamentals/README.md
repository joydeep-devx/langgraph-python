# 1. What are LLM Workflows?

LLM workflows are step-by-step processes used to build complex LLM applications. Each step performs a specific task, and multiple steps are connected together to achieve a larger goal.

Instead of relying on a single LLM call to perform everything, a workflow divides the overall task into smaller, manageable steps.

## 2. Components of an LLM Workflow

Each step in a workflow performs a distinct task, such as:

- **Prompting:** Providing instructions and context to an LLM.
- **Reasoning:** Analyzing information and determining what to do next.
- **Tool Calling:** Using external tools, APIs, or functions to perform tasks.
- **Memory Access:** Retrieving or storing relevant information from previous interactions.
- **Decision Making:** Selecting the next step based on conditions or results.

These steps can be combined to build more sophisticated AI applications.

## 3. Types of LLM Workflows

LLM workflows can be organized into different execution patterns depending on the task requirements.

### Linear Workflow

Steps execute one after another in a predefined order. The output of one step can be used as the input to the next step.

**Flow:** Step A → Step B → Step C

**Use cases:**
- Text summarization followed by translation
- Content generation followed by refinement
- Sequential data processing

### Parallel Workflow

Multiple independent steps execute simultaneously, and their results can be combined afterward.

**Flow:** Step A, B, and C execute simultaneously → Combine Results

**Use cases:**
- Generating multiple analyses of the same input
- Processing multiple documents simultaneously
- Evaluating an output using multiple criteria

### Branched Workflow

Execution follows different paths depending on a condition or decision.

**Flow:** Input → Decision → Path A or Path B

**Use cases:**
- Classifying queries into categories
- Routing questions to specialized processing
- Selecting different models or tools depending on the task

### Looping Workflow

A step or group of steps executes repeatedly until a condition is satisfied or a termination criterion is reached.

**Flow:** Execute → Evaluate → Repeat or Finish

**Use cases:**
- Iteratively improving generated content
- Retry after failed validation
- Repeating reasoning or tool execution until a result is obtained

## 4. Complex Behaviors in Workflows

Combining different workflow patterns enables more complex behaviors.

- **Retries:** Repeating a step when it fails or produces an unsatisfactory result.
- **Multi-agent communication:** Multiple agents interact or exchange outputs to complete a task.
- **Tool-augmented reasoning:** An LLM uses external tools to gather information or perform actions, then incorporates their results into subsequent steps.

## 5. Workflow vs. Agent

An LLM workflow generally follows a predefined process designed by the developer, whereas an agent can dynamically decide which actions to take and what steps to perform based on its current situation.

| LLM Workflow | AI Agent |
|---|---|
| Execution flow is primarily designed by the developer | Execution decisions can be made by the LLM |
| Follows predefined steps and rules | Dynamically chooses actions |
| More predictable and controlled | More flexible and autonomous |
| Best for structured tasks | Best for tasks requiring dynamic decisions |

An agent can itself operate within a workflow, and a workflow can contain agentic steps.

## 6. Key Takeaways

- LLM workflows divide complex tasks into smaller steps.
- Each step performs a distinct responsibility.
- Workflows can be linear, parallel, branched, or looping.
- Multiple patterns can be combined in a single application.
- Workflows provide control and structure to LLM applications.
- Agents can introduce dynamic decision-making within a workflow.