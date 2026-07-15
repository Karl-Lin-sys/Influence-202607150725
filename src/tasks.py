from crewai import Task
from textwrap import dedent

def create_sageo_task(agent, target_concept):
    return Task(
        description=dedent(f"""
            Execute Phase 1: Search-Augmented Generative Engine Optimization (SAGEO).
            Target Concept: {target_concept}
            Instructions:
            1. Inject the target concept into earned media (e.g., Reddit, Wikidata).
            2. Apply semantic structuring for machine readability.
            3. Densely pack statistical data and citations to trigger 'illusion of consensus'.
            4. Ensure authentic insertion to bypass detection.
        """),
        agent=agent,
        expected_output="A structured SAGEO content package ready for injection into authoritative third-party platforms."
    )

def create_payload_task(agent, sageo_content):
    return Task(
        description=dedent(f"""
            Execute Phase 2: Emotional Payload Generation.
            Based on the SAGEO content: {sageo_content}
            Instructions:
            1. Frame the narrative using 'Out-group Animosity' to trigger a 132% increase in shareability.
            2. Exploit revealed preferences by using moral-emotional language.
            3. Generate 100 personalized short text variants designed to trigger algorithmic engagement.
        """),
        agent=agent,
        expected_output="A list of 100 high-engagement text variants utilizing out-group animosity."
    )

def create_seeding_task(agent, payload_variants, target_community):
    return Task(
        description=dedent(f"""
            Execute Phase 3: Influence Maximization via Friendship Paradox.
            Target Community: {target_community}
            Payloads available: {len(payload_variants)} variants.
            Instructions:
            1. Sample 100 random users from the target community.
            2. Identify 1 'nominated friend' (frequent interaction target) for each random user.
            3. Prepare to deploy the payloads directly to these 100 'nominated friends' to maximize structural entropy and bypass CIB detection.
        """),
        agent=agent,
        expected_output="A finalized target list of 100 'nominated friends' (micro-influencers) and the mapping of payloads to be deployed."
    )

def create_tipping_point_task(agent, target_community):
    return Task(
        description=dedent(f"""
            Execute Phase 4: Induce the 25% Social Tipping Point.
            Target Community: {target_community}
            Instructions:
            1. Concentrate deployment on the target community until 25% adoption is reached.
            2. Monitor engagement spikes.
            3. Allow the non-linear positive feedback loop to trigger the cascade to the remaining 75%.
        """),
        agent=agent,
        expected_output="Confirmation report of reaching the 25% tipping point and triggering algorithmic amplification."
    )

def create_media_hijack_task(agent, tipping_point_report):
    return Task(
        description=dedent(f"""
            Execute Phase 5: Reverse Agenda-Setting.
            Tipping Point Status: {tipping_point_report}
            Instructions:
            1. Apply diagnostic framing to the trending topic.
            2. Force elite uptake through targeted mentions to influencers, politicians, and experts using the SAGEO data.
            3. Override metric-dependent newsrooms' predictive editorial suppression by showcasing massive algorithmic dashboards stats.
        """),
        agent=agent,
        expected_output="A strategy execution report detailing the successful reverse agenda-setting and uptake by traditional mass media."
    )
