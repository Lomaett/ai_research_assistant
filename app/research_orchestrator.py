from agents import Runner, trace, gen_trace_id
from ai_agents import search_agent, planner_agent, writer_agent
import asyncio

class ResearchManager:

    async def run(self, query: str):
        """ Run the deep research process, yielding the status updates and the final report"""
        trace_id = gen_trace_id()
        with trace("Research trace", trace_id=trace_id):
            print(f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}")
            yield f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}"
            print("Starting research...")
            search_plan = await self.plan_searches(query)
            yield "Searches planned, starting to search..."     
            search_results = await self.perform_searches(search_plan)
            yield "Searches complete, writing report..."
            report = await self.write_report(query, search_results)
            yield "Report written, saving..."
            with open("reports/report.md", "w") as f:
                f.write(report.content)
            yield report.content
        

    async def plan_searches(self, query: str) -> planner_agent.web_search_plan:
        """ Plan the searches to perform for the query """
        print("Planning searches...")
        result = await Runner.run(
            planner_agent.planner_agent,
            f"Query: {query}",
        )
        print(f"Will perform {len(result.final_output.web_search_items)} searches")
        return result.final_output_as(planner_agent.web_search_plan)

    async def perform_searches(self, search_plan: planner_agent.web_search_plan) -> list[str]:
        """ Perform the searches to perform for the query """
        print("Searching...")
        num_completed = 0
        tasks = [asyncio.create_task(self.search(item)) for item in search_plan.web_search_items]
        results = []
        for task in asyncio.as_completed(tasks):
            result = await task
            if result is not None:
                results.append(result)
            num_completed += 1
            print(f"Searching... {num_completed}/{len(tasks)} completed")
        print("Finished searching")
        return results

    async def search(self, item: planner_agent.web_search_item) -> str | None:
        """ Perform a search for the query """
        input = f"Search term: {item.query}\nReason for searching: {item.reasoning}"
        try:
            result = await Runner.run(
                search_agent.search_agent,
                input,
            )
            return str(result.final_output)
        except Exception:
            return None

    async def write_report(self, query: str, search_results: list[str]) -> writer_agent.Report:
        """ Write the report for the query """
        print("Thinking about report...")
        input = f"Original query: {query}\nSummarized search results: {search_results}"
        result = await Runner.run(
            writer_agent.writer_agent,
            input,
        )

        print("Finished writing report")
        return result.final_output_as(writer_agent.Report)
    
    # async def send_email(self, report: writer_agent.Report) -> None:
    #     print("Writing email...")
    #     result = await Runner.run(
    #         email_agent.email_agent,
    #         report.content,
    #     )
    #     print("Email sent")
    #     return report