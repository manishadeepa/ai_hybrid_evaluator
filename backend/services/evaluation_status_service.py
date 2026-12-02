"""Evaluation progress derived from finalized, identity-scoped result and response records."""

EVALUATION_STATUSES = ("Pending", "In Progress", "Completed")


def set_response_evaluation_status(response_repository, candidate_ids, assessment_id, test_id, status):
    """Persist evaluation_status ('Pending' | 'In Progress' | 'Completed') on submitted response records."""
    if status not in EVALUATION_STATUSES:
        raise ValueError(f"Invalid evaluation status: {status}")
    if not assessment_id or not test_id or response_repository is None:
        return []
    from backend.repositories.json_repository import json_document_exists
    file_path = getattr(response_repository, "file_path", None)
    if file_path is not None and not json_document_exists(file_path):
        return []
    updated = []
    for candidate_id in candidate_ids or ():
        cid = str(candidate_id or "").strip()
        if not cid:
            continue
        record = response_repository.get(cid, assessment_id, test_id)
        if not isinstance(record, dict):
            continue
        current = record.get("evaluation_status")
        if current == "Completed" and status != "Completed":
            continue
        if current == status:
            continue
        record["evaluation_status"] = status
        updated.append(response_repository.save(record))
    return updated


def summarize_evaluation(assessment_id, test_id, candidate_ids, results, *, candidate_id=None, active=False, in_progress_ids=None):
    assigned = {value.strip() for value in candidate_ids if isinstance(value, str) and value.strip()}
    scope = assigned if candidate_id is None else ({candidate_id} if candidate_id in assigned else set())
    completed = {str(row.get("candidate_id", "")) for row in results
                 if isinstance(row, dict) and assessment_id and test_id and row.get("assessment_id") == assessment_id and row.get("test_id") == test_id
                 and row.get("evaluation_status") == "completed"
                 and str(row.get("candidate_id", "")) in scope}
    in_progress = {
        str(cid).strip() for cid in (in_progress_ids or ())
        if isinstance(cid, str) and cid.strip() in scope
    } - completed
    total = len(scope)
    status = ("Completed" if total and len(completed) == total else
              "In Progress" if completed or in_progress or (active and total) else "Pending")
    return {"status": status, "completed": len(completed), "total": total}
