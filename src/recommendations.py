def generate_recommendations(
    temperature,
    rainfall,
    traffic,
    air_quality,
    accidents
):

    recommendations = []

    # Traffic
    if traffic >= 80:
        recommendations.append(
            "🚦 High traffic detected: Optimize traffic signals and deploy traffic management teams."
        )

    elif traffic >= 60:
        recommendations.append(
            "🚦 Moderate traffic detected: Monitor major roads and intersections."
        )


    # Air Quality
    if air_quality >= 200:
        recommendations.append(
            "🌫️ Critical air quality: Issue health advisories and reduce high-emission activities."
        )

    elif air_quality >= 150:
        recommendations.append(
            "🌫️ Poor air quality: Increase pollution monitoring."
        )


    # Rainfall
    if rainfall >= 50:
        recommendations.append(
            "🌧️ Heavy rainfall detected: Check drainage systems and flood-prone areas."
        )

    elif rainfall >= 20:
        recommendations.append(
            "🌧️ Significant rainfall: Monitor waterlogging and drainage."
        )


    # Accidents
    if accidents >= 8:
        recommendations.append(
            "🚑 High accident rate: Increase emergency response and road safety monitoring."
        )

    elif accidents >= 5:
        recommendations.append(
            "🚑 Elevated accidents: Monitor accident-prone roads."
        )


    # Temperature
    if temperature >= 40:
        recommendations.append(
            "🌡️ Extreme temperature: Issue heat alerts and provide public cooling facilities."
        )


    # No major issue
    if not recommendations:
        recommendations.append(
            "✅ No major issues detected. Continue normal city monitoring."
        )


    return recommendations
