from crewai import Task
from agents.research_agent import researcher
from agents.writer_agent import writer


research_task = Task(
    description="""
        Investigate the cybersecurity case reported by the user.

        User case: {case}

        Responsibilities:
        - Understand the reported incident.
        - Identify possible cyber attacks.
        - Identify potential vulnerabilities.
        - Analyze available evidence.
        - Research relevant cybersecurity information.
        - Identify possible root causes.
        - Determine incident severity.
        - Identify missing information.

        Separate verified findings from assumptions.
        Perform only passive or authorized investigation.
        Do not fabricate evidence or sources.
    """,
    expected_output="""
        A detailed research report containing:
        1. Incident summary
        2. Possible attack types
        3. Potential vulnerabilities
        4. Possible root causes
        5. Supporting evidence
        6. Risk and severity assessment
        7. Research sources
        8. Missing information
    """,
    agent=researcher
)


writing_task = Task(
    description="""
        Analyze the research findings and prepare a
        comprehensive cybersecurity investigation report.

        User case: {case}

        Combine all research findings, potential threats,
        vulnerabilities, risks and recovery recommendations
        into a single report.

        Use simple language and distinguish verified facts
        from suspected causes.
    """,

    expected_output="""
        A complete Markdown report containing:

        # Cybersecurity Investigation Report

        ## 1. Executive Summary
        ## 2. Reported Incident
        ## 3. Potential Cyber Attacks
        ## 4. Identified and Suspected Vulnerabilities
        ## 5. Evidence and Research Findings
        ## 6. Risk and Severity Assessment
        ## 7. Immediate Protective Actions
        ## 8. Step-by-Step Recovery Plan
        ## 9. Future Prevention
        ## 10. Official Reporting Channels
        ## 11. References
        ## 12. Conclusion and Limitations
    """,

    agent=writer,
    context=[research_task],
    output_file="reports/cyber_report.md",
    markdown=True
)
