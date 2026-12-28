import asyncio
import logging
import time
from uuid import uuid4
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

from crewai import Crew, Process
from agents.manager_agent import manager
from agents.research_agent import researcher
from agents.writer_agent import writer
from tasks.task import research_task, writing_task


async def main():

    cyber_case_1 = """
        Issued in November 2026, attackers exploit active,
        authenticated WhatsApp Web sessions to take over
        accounts and initiate fraudulent transfers to contacts.
    """

    case_id = str(uuid4())

    print("Initializing Crew...", flush=True)

    cyber_crew = Crew(
        agents=[researcher, writer],
        manager_agent=manager,
        process=Process.hierarchical,
        tasks=[
            research_task,
            writing_task
        ],
        verbose=True
    )

    print("Starting investigation...", flush=True)

    start_time = time.perf_counter()

    result = await cyber_crew.kickoff_async(
        inputs={
            "case": cyber_case_1,
            "case_id": case_id
        }
    )

    end_time = time.perf_counter()

    print(result.raw)
    print(f"Report saved: reports/{case_id}.md")
    print(f"Execution time: {end_time - start_time:.2f} seconds")
    print(f"Token usage: {cyber_crew.usage_metrics}")


if __name__ == "__main__":
    asyncio.run(main())