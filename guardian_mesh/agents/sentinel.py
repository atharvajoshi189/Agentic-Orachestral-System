import json
from typing import Dict, Any

class SentinelAgent:
    def __init__(self):
        self.name = "Sentinel"
    
    def validate(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validates the worker output against a strict schema.
        """
        worker_output = state.get("worker_output", {})
        logs = state.get("logs", [])
        
        logs.append(f"[{self.name}] (Zero-Trust) Validating output...")
        
        # Expected Schema:
        # {
        #   "status": "success",
        #   "data": { ... }
        # }
        
        errors = []
        
        if not isinstance(worker_output, dict):
            errors.append("Output must be a dictionary.")
            state["is_valid"] = False
            state["sentinel_feedback"] = "Output must be a dictionary."
            logs.append(f"[{self.name}] Validation FAILED: Output must be a dictionary.")
            state["logs"] = logs
            return state
        
        # Zero-Trust Mindset: verify everything.
        if worker_output.get("status") != "success":
            errors.append(f"Expected status 'success', got '{worker_output.get('status')}'.")
            
        # Strict Schema Validation: 'item', 'price'
        # Semantic Validation: 'price' > 0
        
        if "data" not in worker_output:
            errors.append("Missing required field 'data'.")
        else:
            data = worker_output["data"]
            
            # Check for 'item'
            if "item" not in data:
                errors.append("Missing required field 'item'.")
            
            # Check for 'price' - CRITICAL if missing
            if "price" not in data:
                errors.append("CRITICAL_FAILURE: Missing required field 'price'.")
            else:
                price = data.get("price")
                if isinstance(price, str):
                     errors.append(f"Type Error: 'price' is string, expected number. Got '{price}'.")
                elif not isinstance(price, (int, float)):
                    errors.append("Field 'price' must be a number.")
                elif price <= 0:
                    errors.append(f"Semantic Error: 'price' must be positive. Got {price}.")

        if errors:
            state["is_valid"] = False
            state["sentinel_feedback"] = " | ".join(errors)
            logs.append(f"[{self.name}] Validation FAILED: {state['sentinel_feedback']}")
            if "CRITICAL_FAILURE" in state["sentinel_feedback"]:
                logs.append(f"[{self.name}] [ALERT] CRITICAL_FAILURE detected. Routing to Architect for urgent repair.")
        else:
            state["is_valid"] = True
            state["sentinel_feedback"] = None
            logs.append(f"[{self.name}] Validation PASSED.")
            
        state["logs"] = logs
        return state
