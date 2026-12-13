**Evidence against demand**

The supplied issue titles show resume/resume-adjacent pain, but they are bug reports, not demand signals. LangGraph issues #7417, #9964, #10148, and #10154 describe silent re-execution, stale resumed writes, and superseded-checkpoint resume failures ([issues](https://github.com/langchain-ai/langgraph/issues/7417), [#9964](https://github.com/langchain-ai/langgraph/issues/9964), [#10148](https://github.com/langchain-ai/langgraph/issues/10148), [#10154](https://github.com/langchain-ai/langgraph/issues/10154)). AutoGen #8451 reports duplicate/stale selector history on rollback ([issue](https://github.com/microsoft/autogen/issues/8451)); #7265 asks for production reliability patterns ([issue](https://github.com/microsoft/autogen/issues/7265)). CrewAI #10503 reports context/resource leaks on resume/cleanup ([issue](https://github.com/crewAIInc/crewAI/issues/10503)); #9364 reports scope violations in writable memory ([issue](https://github.com/crewAIInc/crewAI/issues/9364)). A2A #2568 flags ambiguous input-required concurrency ([issue](https://github.com/a2aproject/A2A/issues/2568)); #2061 is a closed multi-turn/context proposal ([issue](https://github.com/a2aproject/A2A/issues/2061)). These support “resume correctness is fragile,” not “buyers will pay for a feed.”

**Plausible buyer**

Platform/agent-platform teams running long-lived, multi-agent workflows with approvals, retries, and audit needs—e.g. LangGraph/AutoGen/CrewAI adopters in operations or customer-support automation. They need durable task state and bounded context, not another chat archive.

**Falsifiable next test**

Run a read-only, cursor-based resume feed against one repo’s issue/task history. Define a cursor (stable ID or timestamp), page size, and dedupe key. Measure: missed events, duplicate resumes, latency, and whether a resumed agent repeats completed work. Falsify if the feed cannot reconstruct a known interrupted workflow without re-reading full history or if duplicate/incorrect resumes exceed a pre-set threshold (e.g. >2% of test cases). Compare against full-history reload.

**Recommendation**

Build a bounded, cursor-based, read-only resume feed first: stable cursor, page cap, snapshot/version metadata, and explicit “unknown” handling. Avoid broad integrations until it proves correct resumption and low duplicate work. Pricing excerpts for Zulip/Slack are not evidence of agent-resume demand ([Zulip](https://zulip.com/plans/), [Slack](https://slack.com/pricing)).
