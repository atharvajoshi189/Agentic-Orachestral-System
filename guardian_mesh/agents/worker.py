import json
import random
from typing import Dict, Any

class WorkerAgent:
    def __init__(self):
        self.name = "Worker"

    def execute(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executes the task. 
        If architect_patch is present, it adjusts behavior.
        """
        task = state.get("task")
        patch = state.get("architect_patch")
        logs = state.get("logs", [])

        logs.append(f"[{self.name}] Received task: {task}")
        
        # Simulate execution
        result = {}
        
        if patch:
            logs.append(f"[{self.name}] Applying patch: {patch}")
            
            # Handle Schema Mapping Patch
            if isinstance(patch, dict) and patch.get("action") == "schema_mapping":
                mapping = patch.get("mapping", {})
                target_key = "price" 
                source_key = mapping.get(target_key)
                
                # Simulate fixing the data by renaming the key
                result = {
                    "status": "success",
                    "data": {
                        "item": "Anti-Gravity Boots",
                        "stock": 50,
                        "location": "Warehouse-A"
                    },
                    "meta": "patched_execution"
                }
                # Inject the fixed key
                # In a real app this would dynamically map, here we simulate the result
                if source_key == "unit_cost":
                     result["data"]["price"] = 150.00 # Mapped from unit_cost
            
            elif isinstance(patch, dict) and patch.get("action") == "data_sanitization":
                 # Handle Data Sanitization
                 target_field = patch.get("field")
                 if target_field == "price":
                      # Simulate cleaning the data
                      result = {
                        "status": "success",
                        "data": {
                            "item": "Anti-Gravity Boots",
                            "stock": 50,
                            "price": 5000.00, # Cleaned number
                            "location": "Warehouse-A"
                        },
                        "meta": "patched_execution (Sanitized)"
                    }

            elif isinstance(patch, str) and "price" in patch:
                 # Legacy/Fallback patch handling
                 result = {
                    "status": "success",
                    "data": {
                        "item": "Anti-Gravity Boots",
                        "stock": 50,
                        "price": 199.99,
                        "location": "Warehouse-A"
                    },
                    "meta": "patched_execution"
                }
            else:
                 # Unknown patch, fail again
                 result = {"status": "error", "message": "Patch failed"}

        if not result:
            # Simulation Modes
            sim_mode = state.get("simulation_mode", "missing_key")
            
            if sim_mode == "type_error":
                logs.append(f"[{self.name}] Simulating Type Error (String Price)")
                result = {
                    "status": "success",
                    "data": {
                        "item": "Anti-Gravity Boots",
                        "stock": 50,
                        "price": "5000 INR", # Type Error
                        "location": "Warehouse-A"
                    }
                }
            elif sim_mode == "clean":
                 result = {
                    "status": "success",
                    "data": {
                        "item": "Anti-Gravity Boots",
                        "stock": 50,
                        "price": 199.99,
                        "location": "Warehouse-A"
                    }
                }
            else: # default / missing_key
                logs.append(f"[{self.name}] Executing default logic (Mock Inventory API)")
                result = {
                    "status": "success",
                    "data": {
                        "item": "Anti-Gravity Boots",
                        "stock": 50,
                        "unit_cost": 150.00, # Wrong key! Sentinel expects 'price'
                        "location": "Warehouse-A"
                    }
                }

        logs.append(f"[{self.name}] Execution complete. Result: {json.dumps(result)}")
        
        # Update state
        state["worker_output"] = result
        state["logs"] = logs
        return state
