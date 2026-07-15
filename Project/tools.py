from pathlib import Path

from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun


# ----------------------------------------------------
# DuckDuckGo Search Tool
# ----------------------------------------------------

duck_search = DuckDuckGoSearchRun()


# ----------------------------------------------------
# Save Report Tool
# ----------------------------------------------------

@tool
def save_report(report: str) -> str:
    """
    Save the generated report into output/reports.txt
    """

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    file_path = output_dir / "reports.txt"

    with open(file_path, "a", encoding="utf-8") as file:

        file.write("\n")
        file.write("=" * 80)
        file.write("\n")

        file.write(report)

        file.write("\n")
        file.write("=" * 80)
        file.write("\n\n")

    return f"Report successfully saved to {file_path}"


tools = [

    duck_search,

    save_report

]