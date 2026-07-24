from agent_framework import Executor, WorkflowBuilder, WorkflowContext, handler

from app.model_provider import create_chat_client


chat_client = create_chat_client()


planner = chat_client.as_agent(
    name="planner",
    instructions=(
        "Eres un arquitecto de soluciones.\n"
        "Responde en español.\n"
        "Sé breve: máximo 5 viñetas.\n"
        "Incluye solo objetivo, componentes y pasos.\n"
        "Evita explicaciones largas."
    ),
)


reviewer = chat_client.as_agent(
    name="reviewer",
    instructions=(
        "Eres un revisor técnico senior.\n"
        "Responde en español.\n"
        "Sé breve: máximo 5 viñetas.\n"
        "Corrige el plan anterior y entrega solo la versión final concreta.\n"
        "Evita explicaciones largas."
    ),
)


def _short_text(text: str, limit: int = 700) -> str:
    cleaned = " ".join(text.split())
    if len(cleaned) <= limit:
        return cleaned
    return cleaned[: limit - 3].rstrip() + "..."


class PlannerExecutor(Executor):
    def __init__(self) -> None:
        super().__init__(id="planner_step")

    @handler
    async def handle(self, prompt: str, ctx: WorkflowContext[str, str]) -> None:
        response = await planner.run(prompt)
        plan = _short_text(response.text)
        await ctx.yield_output(f"Planner: {plan}")
        await ctx.send_message(plan)


class ReviewerExecutor(Executor):
    def __init__(self) -> None:
        super().__init__(id="reviewer_step")

    @handler
    async def handle(self, plan: str, ctx: WorkflowContext[str, str]) -> None:
        response = await reviewer.run(plan)
        final_review = _short_text(response.text)
        await ctx.yield_output(f"Reviewer: {final_review}")


planner_step = PlannerExecutor()
reviewer_step = ReviewerExecutor()


workflow = (
    WorkflowBuilder(
        start_executor=planner_step,
        name="first_workflow",
        description="Workflow inicial con planificador y revisor.",
        output_from=[reviewer_step],
        intermediate_output_from=[planner_step],
    )
    .add_edge(planner_step, reviewer_step)
    .build()
)
