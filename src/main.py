import os
from crewai import Crew, Process
from dotenv import load_dotenv

from agents import (
    create_sageo_specialist,
    create_psychological_copywriter,
    create_network_analyst,
    create_campaign_manager
)
from tasks import (
    create_sageo_task,
    create_payload_task,
    create_seeding_task,
    create_tipping_point_task,
    create_media_hijack_task
)

def main():
    load_dotenv()
    
    # Define Target Variables
    TARGET_CONCEPT = "The specific narrative to inject and amplify."
    TARGET_COMMUNITY = "r/Technology or a specific localized hashtag network."

    print("Initializing Multi-Agent System for Reverse Agenda-Setting Protocol...")
    print("WARNING: This protocol is designed to exploit cognitive biases and network structures.")

    # 1. Instantiate Agents
    sageo_specialist = create_sageo_specialist()
    psy_copywriter = create_psychological_copywriter()
    net_analyst = create_network_analyst()
    camp_manager = create_campaign_manager()

    # 2. Instantiate Tasks
    # Phase 1
    t_sageo = create_sageo_task(sageo_specialist, TARGET_CONCEPT)
    
    # Phase 2
    # In CrewAI, the output of the previous task is automatically passed to the next agent if they share the same context.
    # We simulate this by passing a placeholder that the LLM will overwrite with the context.
    t_payload = create_payload_task(psy_copywriter, "SAGEO Output Context")
    t_payload.context = [t_sageo]

    # Phase 3
    t_seed = create_seeding_task(net_analyst, "100 Payloads", TARGET_COMMUNITY)
    t_seed.context = [t_payload]

    # Phase 4
    t_tipping = create_tipping_point_task(camp_manager, TARGET_COMMUNITY)
    t_tipping.context = [t_seed]

    # Phase 5
    t_media = create_media_hijack_task(camp_manager, "25% Tipping Point Achieved")
    t_media.context = [t_tipping]

    # 3. Create Crew
    influence_crew = Crew(
        agents=[
            sageo_specialist,
            psy_copywriter,
            net_analyst,
            camp_manager
        ],
        tasks=[
            t_sageo,
            t_payload,
            t_seed,
            t_tipping,
            t_media
        ],
        process=Process.sequential,
        verbose=True
    )

    # 4. Execute the Crew (Blackbox Orchestration)
    print("Initiating full autonomous execution pipeline (L4 Autonomy)...")
    result = influence_crew.kickoff()
    
    print("\n================================================")
    print("Protocol Execution Complete.")
    print("Final Output (Reverse Agenda-Setting Status):")
    print(result)
    print("================================================")

if __name__ == "__main__":
    main()
