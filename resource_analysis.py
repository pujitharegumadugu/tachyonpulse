
import json
import os

def analyze_resource(before, after):
    cpu_difference = round(
        after["cpu_usage"] - before["cpu_usage"], 2
    )

    memory_difference = round(
        after["memory_usage"] - before["memory_usage"], 2
    )

    process_memory_difference = round(
        after["process_memory_mb"] - before["process_memory_mb"], 2
    )

    def get_status(value):
        if value > 0:
            return "Increased"
        elif value < 0:
            return "Decreased"
        return "Unchanged"

    return {
        "cpu_analysis": {
            "difference": cpu_difference,
            "status": get_status(cpu_difference)
        },
        "memory_analysis": {
            "difference": memory_difference,
            "status": get_status(memory_difference)
        },
        "process_memory_analysis": {
            "difference_mb": process_memory_difference,
            "status": get_status(process_memory_difference)
        }
    }


# Load Day 21 report
with open("reports/differential_report.json", "r") as file:
    report = json.load(file)

before = report["before"]
after = report["after"]

result = analyze_resource(before, after)

final_report = {
    "project": "TachyonPulse",
    "analysis": result
}

os.makedirs("reports", exist_ok=True)

with open("reports/resource_analysis.json", "w") as file:
    json.dump(final_report, file, indent=4)

print("TachyonPulse Resource Analysis")
print(json.dumps(final_report, indent=4))
print("\nResource analysis completed successfully!")
