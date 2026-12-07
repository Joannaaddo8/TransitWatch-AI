# ------------------------------------------------------------
# OPERATIONAL SUMMARY ENGINE
# ------------------------------------------------------------
# Builds a plain-language summary of the transit analytics.
#
# This summary is rule-based: it is generated from the computed
# metrics with fixed logic, not by an LLM or AI agents.
# An LLM-generated summary (CrewAI + Mistral) is planned, see README.


def generate_operational_summary(analysis, worst_route_limit=3):
    route_summary = analysis.get("route_summary", {})
    delay_by_hour = analysis.get("delay_by_hour", {})

    total_trips = analysis.get("total_trips", 0)
    delayed_trips = analysis.get("delayed_trips", 0)
    on_time_trips = analysis.get("on_time_trips", 0)

    delay_frequency = (
        round((delayed_trips / total_trips) * 100, 2)
        if total_trips else 0
    )

    reliability_score = (
        round((on_time_trips / total_trips) * 100, 2)
        if total_trips else 0
    )

    worst_routes = sorted(
        route_summary.items(),
        key=lambda item: item[1]["reliability_score"]
    )[:worst_route_limit]

    peak_hour = (
        max(delay_by_hour, key=delay_by_hour.get)
        if delay_by_hour else "N/A"
    )

    worst_route_names = [f"Route {route}" for route, _ in worst_routes]

    worst_route_text = (
        ", ".join(worst_route_names)
        if worst_route_names else "N/A"
    )

    return {
        "title": "Operational Summary",
        "method": "Rule-based analytics (no LLM)",
        "metrics": {
            "total_trips": total_trips,
            "delayed_trips": delayed_trips,
            "on_time_trips": on_time_trips,
            "reliability_score": reliability_score,
            "delay_frequency_percent": delay_frequency,
            "peak_disruption_hour": peak_hour,
            "worst_routes": worst_route_names,
        },
        "summary": (
            f"TransitWatch AI analyzed {total_trips} trips. "
            f"Overall reliability is {reliability_score}% and delay frequency is "
            f"{delay_frequency}%. The highest disruption period is around {peak_hour}. "
            f"The lowest-performing routes are {worst_route_text}. "
            f"Recommended action: monitor peak periods, prioritize support for "
            f"lower-performing routes, and consider service adjustments during "
            f"high-disruption hours."
        ),
    }
