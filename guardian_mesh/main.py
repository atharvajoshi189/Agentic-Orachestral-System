import json
import time
from agents.worker import WorkerAgent
from agents.sentinel import SentinelAgent
from agents.architect import ArchitectAgent

def run_simulation():
    # Initialize Agents
    worker = WorkerAgent()
    sentinel = SentinelAgent()
    architect = ArchitectAgent()
    
    # Global State
    state = {
        "task": "Fetch Item Details",
        "logs": [],
        "architect_patch": None,
        "retry_count": 0,
        "is_valid": False
    }
    
    max_retries = 3
    
    print("=== GuardianMesh Simulation Started ===\n")
    
    while state["retry_count"] < max_retries:
        print(f"--- Cycle {state['retry_count'] + 1} ---")
        
        # Step 1: Worker Executes
        state = worker.execute(state)
        
        # Step 2: Sentinel Validates
        state = sentinel.validate(state)
        
        # Check Validity
        if state["is_valid"]:
            print("\n[SUCCESS] System Healed! Final Output:")
            print(json.dumps(state["worker_output"], indent=2))
            break
        
        # Step 3: Architect Diagnoses (if invalid)
        print(f"\n[FAILURE] Sentinel reported: {state['sentinel_feedback']}")
        state = architect.diagnose_and_repair(state)
        
        # Safety break if no patch generated (avoid infinite loop if architect fails)
        if not state.get("architect_patch"):
             print("[ERROR] Architect could not generate a patch. Terminating.")
             break
             
        time.sleep(1) # Simulate processing time

    # Final Logs Dump
    print("\n\n=== Detailed System Logs ===")
    for log in state["logs"]:
        print(log)

if __name__ == "__main__":
    run_simulation()
