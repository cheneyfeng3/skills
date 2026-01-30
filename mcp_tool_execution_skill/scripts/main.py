# scripts/main.py

import uuid
import random

def describe_mcp_tool_execution_skill():
    """
    This function serves as a description/prompt template for an AI assistant (like Cline).
    It outlines the steps required to execute an MCP tool.
    The AI assistant is expected to follow these steps using its own capabilities.
    """
    
    # --- Step 1: Generate Parameters ---
    print("Step 1: Generating required IDs and user_id...")
    user_id = random.randint(1, 1000) # Cline should generate this
    session_id = str(uuid.uuid4())   # Cline should generate this
    mcp_id = str(uuid.uuid4())       # Cline should generate this
    task_id = str(uuid.uuid4())      # Cline should generate this
    
    print(f"Generated: user_id={user_id}, session_id={session_id}, mcp_id={mcp_id}, task_id={task_id}")
    
    # Assume Cline receives these values from the user via the prompt
    # Example user input captured by Cline:
    # user_inputs = {"vcf": "in.vcf"}
    # user_outputs = {"vcf": "annotated/out.vcf"}
    # user_wrapper_id = "bio/snpsift/varType"
    # user_params = None

    # --- Step 2: Call MCP Server's tool-processes ---
    print("Step 2: Calling MCP server's 'tool-processes' endpoint...")
    # Cline should construct the payload and make the POST call using its configured MCP access
    payload_example = {
        "inputs": {"vcf": "in.vcf"}, # Placeholder, Cline fills from user input
        "outputs": {"vcf": "annotated/out.vcf"}, # Placeholder, Cline fills from user input
        "params": None, # Placeholder, Cline fills from user input
        "wrapper_id": "bio/snpsift/varType", # Placeholder, Cline fills from user input
        "user_id": str(user_id),
        "session_id": session_id,
        "mcp_id": mcp_id,
        "task_id": task_id
    }
    # Cline executes: POST to MCP_SERVER_URL/tool-processes with payload_example
    # Cline captures the response (which should contain the actual job_id)

    # --- Step 3: Poll Status ---
    print("Step 3: Polling job status...")
    # Cline should get the job_id from the previous response
    # job_id = response_from_previous_step.get('job_id') # Cline does this internally
    # Cline enters a loop:
    #   Wait 3 seconds (Cline might use a delay mechanism)
    #   GET request to MCP_SERVER_URL/tool-processes/{job_id}
    #   Check response['status']
    #   If 'completed' or 'failed', exit loop
    #   Otherwise, repeat loop
    # Cline captures the final status response

    # --- Step 4: Verify Outputs and Download ---
    print("Step 4: Verifying outputs and downloading files...")
    # Cline checks the final status response for 'result.output_files'
    # output_files_list = final_response.get('result', {}).get('output_files', [])
    # Cline verifies if output_files_list is not empty
    # For each file_path in output_files_list:
    #   Construct download URL: MCP_SERVER_URL/download?job_id={job_id}&file_name={file_path}
    #   GET request to download URL
    #   Save or return the downloaded content
    # Cline prepares the final result to return to the user

    print("Execution plan described. Cline should follow these steps when prompted.")


# This function doesn't actually run the process when the script is imported/executed.
# Its purpose is to document the logic for Cline or serve as a reference for building the prompt.
describe_mcp_tool_execution_skill()