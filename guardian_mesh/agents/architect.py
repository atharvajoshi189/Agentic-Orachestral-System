import json
from typing import Dict, Any

class ArchitectAgent:
    def __init__(self):
        self.name = "Architect"
        
    def diagnose_and_repair(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyzes Sentinel feedback and generates a patch for the Worker.
        """
        logs = state.get("logs", [])
        feedback = state.get("sentinel_feedback", "")
        retry_count = state.get("retry_count", 0)
        
        logs.append(f"[{self.name}] Diagnosing failure: {feedback}")
        
        if retry_count >= 3:
            logs.append(f"[{self.name}] Max retries reached. Aborting repair.")
            return state

        # Agentic Intelligence: Analyze payload and feedback
        worker_output = state.get("worker_output", {})
        
        # Extract 'data' if available, otherwise check raw output
        data = worker_output.get("data", {}) if isinstance(worker_output, dict) else {}
        
        patch_instruction = ""
        
        # Check for CRITICAL_FAILURE related to 'price'
        if "CRITICAL_FAILURE" in feedback and "price" in feedback:
            logs.append(f"[{self.name}] Analyzing raw payload for missing 'price' key...")
            
            # Semantic Search for "price" synonyms
            synonyms = ["cost", "unit_cost", "amount", "total"]
            found_key = None
            
            # Simple semantic scan
            for key in data.keys():
                if key in synonyms:
                    found_key = key
                    break
            
            if found_key:
                patch_instruction = {
                    "action": "schema_mapping",
                    "mapping": {"price": found_key},
                    "description": f"Map '{found_key}' to 'price'",
                    "confidence": 0.9
                }
                logs.append(f"[{self.name}] Semantic Analysis: Found potential price field '{found_key}'.")
                logs.append(f"[{self.name}] Generated Mapping Patch: 'price' = '{found_key}' (Confidence: 0.9)")
            else:
                 patch_instruction = "Retry with 'price' field."
                 logs.append(f"[{self.name}] unexpected failure: Could not find synonym for 'price'.")

        elif "Type Error" in feedback and "price" in feedback:
            # Handle String vs Number issue
            logs.append(f"[{self.name}] Detected Type Error for 'price'. Attempting sanitization...")
            val = data.get("price")
            if isinstance(val, str) and ("INR" in val or "$" in val):
                 patch_instruction = {
                    "action": "data_sanitization",
                    "field": "price",
                    "operation": "regex_extract",
                    "pattern": r"(\d+(\.\d+)?)", # Extract number
                    "description": "Extract number from string",
                    "confidence": 0.85
                 }
                 logs.append(f"[{self.name}] Generated Sanitization Patch: Extract number from '{val}' (Confidence: 0.85)")
            else:
                # Low confidence scenario
                patch_instruction = {
                    "action": "manual_review",
                    "description": "Unknown string format.",
                    "confidence": 0.4
                }
                state["approval_required"] = True
                logs.append(f"[{self.name}] Low Confidence (0.4). Requesting Human Approval.")

        elif "status" in feedback or "data" in feedback:
             patch_instruction = "Transform output to: {'status': 'success', 'data': {...}}"
             logs.append(f"[{self.name}] Generated patch: {patch_instruction}")
        else:
            patch_instruction = "Generic repair: Retry with standard format"
            logs.append(f"[{self.name}] Generated generic patch.")

        state["architect_patch"] = patch_instruction
        state["retry_count"] = retry_count + 1
        state["logs"] = logs
        
        return state
