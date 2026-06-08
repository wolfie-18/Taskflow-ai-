def review(results):

    for result in results:

        if "No action found" in result:
            return "Workflow execution completed with warnings"

    return "Workflow executed successfully"