# What is Observability?
**Definition:** Observability is the ability to understand the internal behavior of an application by examining the information it produces during execution.

In simple words, observability helps us understand:

- What happened inside our application?
- Which steps were executed?
- What input was received?
- What output was generated?
- Where did an error occur?
- How much time did each operation take?

## Why do we need Observability?

AI applications can behave differently depending on user input, model responses, tool selection, and retrieved context.

Consider a LangGraph chatbot:

1. User asks a question.
2. Application receives the question.
3. LLM processes the input.
4. LLM decides whether to call a tool.
5. Tool executes.
6. LLM generates the final response.

If the chatbot produces an incorrect answer, observability helps identify the problematic step.

## Three Important Aspects

| Aspect | Meaning |
|---|---|
| Tracing | Understanding the sequence of operations |
| Monitoring | Tracking application performance and behavior |
| Debugging | Identifying and fixing problems |

**Key takeaway:** Observability helps us understand not just what output our AI application produced, but also how it produced that output.


# What is LangSmith?

**Definition:** LangSmith is a platform developed by LangChain for observing, debugging, evaluating, and improving LLM applications and AI agents.

It integrates with LangChain and LangGraph applications to capture their execution details.

## Why use LangSmith?

LangSmith provides a dashboard where we can:

- View application execution traces.
- Inspect LLM inputs and outputs.
- Monitor tool calls.
- Identify errors in execution.
- Measure execution time and token usage.
- Debug complex chains and agent workflows.
- Evaluate application outputs.

## What is a LangSmith Project?

A project is a workspace in LangSmith where related application runs are organized.

For example, we can create a project named `AI Chatbot Project` and organize the execution runs of our chatbot under it.

## What Does LangSmith Trace?

**Definition:** A trace represents the execution of an application for a particular request or operation. It records the sequence of operations and their associated information.

In simple words, a trace gives us a detailed execution history of our AI application.

### Example: Tracing a LangGraph Chatbot

Suppose a user asks:

"What is the current temperature in Kolkata?"

The chatbot uses an LLM and a weather tool.

A simplified execution trace:

1. **User Input:** Receives the user's question.
2. **LLM Call:** Model decides it needs weather information.
3. **Tool Call:** Calls `get_weather("Kolkata")`.
4. **Tool Output:** Receives weather information.
5. **Final LLM Call:** Processes the tool result.
6. **Final Response:** Returns the answer to the user.

LangSmith allows us to inspect these operations rather than seeing only the final answer.

### Information Available in a Trace

| Information | What it tells us |
|---|---|
| Inputs | Data passed to an operation |
| Outputs | Result produced by an operation |
| Execution steps | Operations performed |
| Latency | Time taken by an operation |
| Errors | Failures during execution |
| Token usage | Tokens consumed by LLM calls |
| Metadata | Additional information about a run |

### Trace vs Run

- **Run:** An individual operation, such as an LLM call, tool execution, or chain execution.
- **Trace:** The overall execution hierarchy that groups related runs belonging to a particular request.

A trace can contain multiple nested runs.

## What is a Thread and Thread ID?

A **thread** represents a conversation or continuous interaction associated with a particular user or session.

In LangGraph, `thread_id` is commonly used with a checkpointer to identify and preserve conversation state across multiple invocations.

### Example

- First message → Thread ID: `user_101`
- Second message → Thread ID: `user_101`
- Third message → Thread ID: `user_101`

All three interactions belong to the same conversation thread.

### Thread vs Trace vs Run

| Term | Meaning |
|---|---|
| Run | One execution of an operation |
| Trace | Execution hierarchy associated with a request |
| Thread | Groups interactions belonging to a conversation |

**Important:** A thread is not the same as a trace. A thread can contain multiple executions, and each execution can generate its own trace.


## Integrating LangSmith with LangGraph

LangSmith can automatically capture supported LangChain and LangGraph executions when tracing is enabled.

### Step 1: Create a LangSmith Account

1. Visit https://smith.langchain.com/
2. Create an account.
3. Navigate to settings and generate an API key.
4. Create or select a project.

### Step 2: Configure Environment Variables

Add the following variables to your `.env` file:

```env
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_api_key
LANGSMITH_PROJECT=My LangGraph Project
```

Older tutorials may use these legacy variable names:

```env
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_api_key
LANGCHAIN_PROJECT=My LangGraph Project
```

The newer `LANGSMITH_*` naming convention is preferred.

### Step 3: Run Your LangGraph Application

Once tracing is enabled, execute your graph normally.

LangSmith will capture supported execution information and send it to your configured project.

### Step 4: Inspect Traces

1. Open your LangSmith dashboard.
2. Navigate to the tracing/project section.
3. Select your project.
4. Open an execution.
5. Inspect individual runs, inputs, outputs, latency, and errors.

**Security:** Never expose your LangSmith API key in frontend code or public GitHub repositories. Store it in environment variables.



## Why is LangSmith Important for Agentic AI?

Consider an AI agent that:

1. Understands the user's request.
2. Selects an appropriate tool.
3. Calls an external API.
4. Processes the result.
5. Decides whether another operation is necessary.
6. Generates the final response.

As the number of operations increases, debugging becomes more difficult.

LangSmith helps us:

- Understand the agent's execution flow.
- Identify which operation caused an error.
- Inspect model inputs and outputs.
- Identify unnecessary or repeated LLM calls.
- Monitor latency and token consumption.
- Improve application reliability.


## 7. Observability vs Evaluation

These concepts are related but different.

| Observability | Evaluation |
|---|---|
| Helps understand application execution | Helps measure application quality |
| Shows what happened | Measures how well it performed |
| Inspects traces and runs | Uses metrics, datasets, and evaluators |
| Helps with debugging | Helps with quality improvement |

LangSmith supports both observability and evaluation.

For example, we can inspect a chatbot's trace to understand how it generated an answer and then evaluate whether that answer was correct.


## 8. Important Terms to Remember

- **Observability:** Understanding application behavior through execution data.
- **LangSmith:** A platform for tracing, debugging, monitoring, and evaluating LLM applications.
- **Trace:** A record of an application's execution hierarchy.
- **Run:** An individual operation within an execution.
- **Thread:** A collection of related interactions in a conversation.
- **Thread ID:** An identifier used to associate interactions with a particular thread.
- **Latency:** Time taken to complete an operation.
- **Token Usage:** Number of tokens consumed during LLM operations.
- **Tracing:** Recording execution details of an application.

## Official Resources

1. [LangSmith Dashboard](https://smith.langchain.com/)
2. [LangSmith Observability Documentation](https://docs.langchain.com/langsmith/observability)
3. [LangSmith Documentation](https://docs.langchain.com/langsmith/)

## Final Takeaway

LangGraph helps us build AI workflows and agents.

LangSmith helps us understand, trace, debug, and evaluate how those workflows execute.

**Remember:** An AI application should not only generate correct answers; we should also be able to understand and debug the process behind those answers.
