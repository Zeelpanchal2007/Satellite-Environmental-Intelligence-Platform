"""
Local Rule-Based LLM Module - Generates action plans without external APIs.
Uses pattern matching and environmental rules to create detailed recommendations.
"""


def generate_action_plan(data):
    """
    Generate a comprehensive environmental action plan based on data analysis.
    Uses rule-based logic instead of external LLM APIs.
    """
    temperature = data.get('temperature', 30)
    soil_moisture = data.get('soil_moisture', 0.3)
    pollution = data.get('pollution_index', 50)
    vegetation = data.get('vegetation_index', 0.4)
    risk_level = data.get('risk_level', 'MEDIUM')
    city = data.get('city', 'the region')

    problems = []
    causes = []
    impacts = []
    solutions = []
    priorities = []

    # ── Heat Risk Analysis ──
    if temperature > 38:
        problems.append(f"🔴 Extreme Heat Stress detected in {city} (Temperature: {temperature}°C)")
        causes.append("Prolonged high solar radiation, urban heat island effect, reduced cloud cover, and low vegetation density contributing to elevated surface temperatures.")
        impacts.append("Severe risk of heat stroke and dehydration for outdoor workers. Increased electricity demand for cooling. Crop damage and livestock stress. Elevated ground-level ozone formation.")
        solutions.append("⚡ Deploy emergency cooling centers in urban areas. Implement mandatory work-rest cycles during peak hours (12 PM - 4 PM). Install reflective roofing on public buildings. Launch urban afforestation drives targeting heat corridors.")
        priorities.append(('CRITICAL', 'Immediate heat mitigation required'))
    elif temperature > 33:
        problems.append(f"🟠 Elevated Temperature Warning for {city} (Temperature: {temperature}°C)")
        causes.append("Seasonal warming amplified by urbanization and reduced green cover. Concrete surfaces absorbing and re-radiating heat.")
        impacts.append("Increased heat discomfort, higher water demand, stress on vegetation, and elevated energy consumption.")
        solutions.append("🌳 Increase green cover through tree plantation along major roads. Promote cool roof technology. Set up public hydration stations. Issue heat advisory to vulnerable populations.")
        priorities.append(('HIGH', 'Proactive heat management needed'))

    # ── Air Quality Analysis ──
    if pollution > 200:
        problems.append(f"🔴 Severe Air Pollution Alert for {city} (AQI Index: {pollution:.0f})")
        causes.append("High vehicular emissions, industrial discharge, construction dust, stubble burning (seasonal), and stagnant meteorological conditions trapping pollutants near the surface.")
        impacts.append("Acute respiratory problems, aggravation of asthma and cardiovascular diseases. Reduced visibility affecting transportation. Long-term exposure linked to lung cancer and cognitive decline.")
        solutions.append("🏭 Enforce strict emission standards for industries. Implement odd-even vehicle rationing. Deploy anti-smog guns in high-pollution zones. Promote electric public transport. Mandate construction site dust control measures.")
        priorities.append(('CRITICAL', 'Emergency pollution control measures'))
    elif pollution > 100:
        problems.append(f"🟠 Moderate Air Pollution in {city} (AQI Index: {pollution:.0f})")
        causes.append("Vehicular emissions, localized industrial activity, and seasonal dust contributing to degraded air quality.")
        impacts.append("Mild respiratory discomfort for sensitive groups. Reduced outdoor air quality. Gradual impact on urban ecology.")
        solutions.append("🌬️ Expand air quality monitoring network. Promote cycling and public transit. Plant air-purifying species (Neem, Peepal, Areca Palm). Implement green buffer zones around industrial areas.")
        priorities.append(('MODERATE', 'Sustained pollution reduction plan'))
    elif pollution > 50:
        problems.append(f"🟡 Air Quality Needs Attention in {city} (AQI Index: {pollution:.0f})")
        causes.append("Normal urban emissions from traffic and commercial activity.")
        impacts.append("Generally acceptable air quality with minor concerns for highly sensitive individuals.")
        solutions.append("✅ Maintain current green cover. Continue monitoring. Encourage use of public transport and clean fuels.")
        priorities.append(('LOW', 'Preventive measures recommended'))

    # ── Vegetation & Land Cover ──
    if vegetation < 0.2:
        problems.append(f"🔴 Critical Vegetation Loss detected in {city} (Index: {vegetation:.2f})")
        causes.append("Rapid urbanization, deforestation for development, lack of irrigation, prolonged drought conditions, and soil degradation.")
        impacts.append("Loss of biodiversity and natural habitats. Increased soil erosion and flooding risk. Reduced carbon sequestration. Higher urban temperatures.")
        solutions.append("🌿 Launch massive reforestation program targeting native species. Implement urban green corridor policy. Establish community gardens. Mandate minimum 33% green cover in new developments.")
        priorities.append(('CRITICAL', 'Urgent vegetation restoration'))
    elif vegetation < 0.4:
        problems.append(f"🟠 Below-Average Vegetation Cover in {city} (Index: {vegetation:.2f})")
        causes.append("Urban expansion reducing green spaces. Inadequate maintenance of existing vegetation. Water scarcity affecting plant growth.")
        impacts.append("Reduced ecosystem services. Moderate heat island effect. Lower air purification capacity.")
        solutions.append("🌱 Increase urban parks and rooftop gardens. Implement drip irrigation for existing green spaces. Protect remaining natural vegetation zones.")
        priorities.append(('MODERATE', 'Vegetation enhancement plan needed'))

    # ── Soil Moisture Analysis ──
    if soil_moisture < 0.15:
        problems.append(f"🔴 Severe Soil Moisture Deficit in {city} (Moisture: {soil_moisture:.2f})")
        causes.append("Extended dry period, over-extraction of groundwater, poor water management, and inadequate rainfall recharge.")
        impacts.append("Crop failure and agricultural losses. Groundwater depletion. Land subsidence risk. Dust storms and poor air quality.")
        solutions.append("💧 Implement rainwater harvesting at all government buildings. Promote drip irrigation. Build check dams and recharge pits. Regulate groundwater extraction. Shift to drought-resistant crop varieties.")
        priorities.append(('HIGH', 'Water conservation critical'))
    elif soil_moisture < 0.3:
        problems.append(f"🟡 Low Soil Moisture in {city} (Moisture: {soil_moisture:.2f})")
        causes.append("Below-average rainfall and high evapotranspiration rates.")
        impacts.append("Stress on crops and urban vegetation. Increased irrigation demand.")
        solutions.append("💦 Promote mulching and organic farming. Implement water-efficient landscaping. Build community water storage systems.")
        priorities.append(('MODERATE', 'Water management improvement'))

    # ── Combined Risk Assessment ──
    if temperature > 35 and vegetation < 0.3:
        problems.append("⚠️ Combined Heat-Vegetation Stress Syndrome detected")
        causes.append("Low vegetation unable to provide evaporative cooling, creating a positive feedback loop of rising temperatures and vegetation decline.")
        impacts.append("Accelerated desertification risk. Severe urban heat island intensification. Ecological collapse in affected zones.")
        solutions.append("🚨 Emergency green infrastructure deployment. Artificial shade structures in public spaces. Mist cooling systems in critical areas. Fast-growing native tree planting campaign.")

    if pollution > 150 and vegetation < 0.3:
        problems.append("⚠️ Pollution-Vegetation Imbalance detected")
        causes.append("Insufficient green cover to act as natural air purifier. High pollution further damaging remaining vegetation.")
        impacts.append("Compounding health risks from pollution and heat. Reduced natural filtration capacity.")
        solutions.append("🌳 Create pollution barrier green belts around industrial zones. Install bio-walls on major buildings. Promote indoor air-purifying plants in homes and offices.")

    # Fallback if no specific issues detected
    if not problems:
        problems.append(f"✅ Environmental conditions in {city} are within acceptable parameters")
        causes.append("Current environmental factors are within normal ranges for the region and season.")
        impacts.append("No immediate environmental health risks. Continue monitoring for seasonal variations.")
        solutions.append("📊 Maintain regular environmental monitoring. Continue sustainable practices. Plan for seasonal variations and long-term climate adaptation.")
        priorities.append(('LOW', 'Routine monitoring sufficient'))

    # Build summary
    if risk_level == 'HIGH':
        summary = f"🔴 HIGH RISK ALERT for {city}: Immediate intervention required across multiple environmental parameters."
    elif risk_level == 'MEDIUM':
        summary = f"🟡 MODERATE RISK for {city}: Proactive measures recommended to prevent deterioration."
    else:
        summary = f"🟢 LOW RISK for {city}: Environmental conditions are generally favorable. Maintain current practices."

    return {
        'summary': summary,
        'problems': problems,
        'causes': causes,
        'impacts': impacts,
        'solutions': solutions,
        'priorities': priorities,
        'risk_level': risk_level,
        'data_summary': {
            'temperature': temperature,
            'soil_moisture': soil_moisture,
            'pollution_index': pollution,
            'vegetation_index': vegetation
        }
    }
