import ast
import asyncio
from pathlib import Path
from types import SimpleNamespace
import pytest
from backend.services.evaluation_status_service import summarize_evaluation
from ai_hybrid_evaluator.state.facilitator_state import _evaluation_candidate_id
import test_evaluation_result_management as result_tests

def result(cid="C1", **values):
    return {"assessment_id":"A", "test_id":"T", "candidate_id":cid, "evaluation_status":"completed", **values}

@pytest.mark.parametrize("rows,status,count",[([],"Pending",0),([result()],"In Progress",1),([result(),result("C2")],"Completed",2)])
def test_test_status_comes_from_saved_final_results(rows,status,count):
    summary=summarize_evaluation("A","T",["C1","C2","C1"],rows)
    assert summary=={"status":status,"completed":count,"total":2}

def test_zero_scores_and_duplicate_rows_do_not_distort_completion():
    assert summarize_evaluation("A","T",["C1"],[result(total_marks=0),result(total_marks=0)])["status"]=="Completed"

def test_selected_candidate_is_independent_of_other_pending_candidates():
    summary=summarize_evaluation("A","T",["C1","C2"],[result()],candidate_id="C1")
    assert summary=={"status":"Completed","completed":1,"total":1}

@pytest.mark.parametrize("row",[result(assessment_id="OTHER"),result(test_id="OTHER"),result("OTHER"),result(evaluation_status="running",score="100 / 100"),result(evaluation_status="failed")])
def test_other_scopes_or_unfinished_results_do_not_complete_test(row):
    assert summarize_evaluation("A","T",["C1"],[row])["status"]=="Pending"

def test_active_run_is_in_progress_not_completed():
    assert summarize_evaluation("A","T",["C1"],[],active=True)["status"]=="In Progress"
    assert summarize_evaluation("A","T",[],[],active=True)["status"]=="Pending"

class AwaitableValue:
    def __init__(self,value):self.value=value
    def __await__(self):
        async def resolve():return self.value
        return resolve().__await__()

def state_summary(**changes):
    source=Path(__file__).resolve().parents[1] / 'ai_hybrid_evaluator/state/facilitator_state.py'
    cls=next(n for n in ast.parse(source.read_text(encoding='utf-8-sig')).body if isinstance(n,ast.ClassDef) and n.name=='FacilitatorState')
    node=next(n for n in cls.body if isinstance(n,ast.AsyncFunctionDef) and n.name=='evaluation_status_summary')
    node.decorator_list=[]
    namespace={'_evaluation_candidate_id':_evaluation_candidate_id}
    exec(compile(ast.Module(body=[node],type_ignores=[]),str(source),'exec'),namespace)
    assessment={"assessment_id":"A", "name":"Assessment", "test_ids":{"Formative 1":"T"}, "assigned_candidates":["C1","C2"]}
    state=SimpleNamespace(selected_assessment_id="A",selected_assessment_name="Assessment",selected_test_name="Formative 1",selected_evaluation_test="Formative 1",selected_evaluation_candidate="",my_assessments=AwaitableValue([assessment]),_workspace_snapshot={"scope":["A","Assessment","Formative 1",""],"errors":[]},assessment_evaluation_results={"arbitrary display key":result(),"another key":result("C2")},_last_ai_revision=(),ai_run_status="idle")
    for key,value in changes.items():setattr(state,key,value)
    return asyncio.run(namespace['evaluation_status_summary'](state))

def test_placeholder_selection_uses_overall_test_and_ignores_display_keys():
    assert state_summary()["status"]=="Completed"

def test_renamed_candidate_selection_uses_id():
    summary=state_summary(selected_evaluation_candidate="Renamed Candidate (C1)",assessment_evaluation_results={"old label":result()})
    assert summary["status"]=="Completed" and summary["test_completed_count"]==1

def test_refresh_failure_is_not_reported_as_pending():
    assert state_summary(_workspace_snapshot={"scope":["A","Assessment"],"errors":["Cannot read results"]})["status"]=="Unable to load"
    assert state_summary(_workspace_snapshot={})["status"]=="Loading"

def test_running_other_test_cannot_change_selected_test_status():
    summary=state_summary(assessment_evaluation_results={},ai_run_status="running",_last_ai_revision=("R","time","running","Assessment","Other","", "A", "OTHER"))
    assert summary["status"]=="Pending"

@pytest.mark.parametrize("method",["manual","ai"])
def test_saved_manual_and_ai_results_survive_status_reload(method):
    case=result_tests.EvaluationResultTests();case.setUp()
    try:
        case.manual_result() if method=="manual" else case.ai_result()
        normalized=case.service.list_results()
        assert summarize_evaluation(case.key[1],case.key[2],["C1"],normalized)["status"]=="Completed"
    finally:case.doCleanups()


def _seed_submitted_responses(root_dir, aid, tid, assessment_name, test_name, candidate_ids):
    from backend.repositories.response_repository import ResponseRepository
    repo = ResponseRepository(root_dir / "responses.json")
    for cid in candidate_ids:
        repo.save({
            "candidate_id": cid,
            "assessment_id": aid,
            "test_id": tid,
            "assessment_name": assessment_name,
            "test_name": test_name,
            "candidate_name": f"Candidate {cid}",
            "status": "Submitted",
            "evaluation_status": "Pending",
            "answers": {"1": "answer"},
            "marked_for_review": [],
            "violation_count": 0,
            "questions": [{"id": 1, "q_no": "Q1", "question": "Q", "max_marks": 10}],
        })
    return repo


def test_manual_evaluation_lifecycle_persists_pending_in_progress_completed_and_failure():
    case = result_tests.EvaluationResultTests(); case.setUp()
    try:
        from backend.services.manual_evaluation_service import ManualEvaluationService
        aid, tid = case.key[1], case.key[2]
        repo = _seed_submitted_responses(case.root, aid, tid, "A", "Formative 1", ["C1", "C2"])
        manual_svc = ManualEvaluationService(case.manual, case.candidates.assessments.tests)

        # 1. Submitted responses start as Pending
        assert repo.get("C1", aid, tid)["evaluation_status"] == "Pending"
        assert repo.get("C2", aid, tid)["evaluation_status"] == "Pending"
        assert summarize_evaluation(aid, tid, ["C1", "C2"], case.service.list_results())["status"] == "Pending"

        # 2. Starting manual evaluation for C1 persists In Progress
        manual_svc.start_evaluation(
            candidate_id="C1", assessment_id=aid, test_id=tid, facilitator_id="F001", role="facilitator"
        )
        assert repo.get("C1", aid, tid)["evaluation_status"] == "In Progress"
        assert repo.get("C2", aid, tid)["evaluation_status"] == "Pending"

        # Multi-candidate independence + overall status must be In Progress (not Completed)
        in_prog = [r["candidate_id"] for r in repo.get_all() if r.get("evaluation_status") == "In Progress"]
        assert summarize_evaluation(aid, tid, ["C1", "C2"], case.service.list_results(), candidate_id="C1", in_progress_ids=in_prog)["status"] == "In Progress"
        assert summarize_evaluation(aid, tid, ["C1", "C2"], case.service.list_results(), candidate_id="C2", in_progress_ids=in_prog)["status"] == "Pending"
        assert summarize_evaluation(aid, tid, ["C1", "C2"], case.service.list_results(), in_progress_ids=in_prog)["status"] == "In Progress"

        # 5. Failure during manual evaluation save must NOT mark Completed
        with pytest.raises(ValueError):
            manual_svc.evaluate_and_save(
                candidate_id="C1", assessment_name="A", test_name="Formative 1",
                responses=[{"q_no": "Q1", "question": "Q", "response": "ans", "max_marks": 10, "awarded_marks": 999}],
                test_id=tid, facilitator_id="F001", role="facilitator",
            )
        assert repo.get("C1", aid, tid)["evaluation_status"] == "In Progress"

        # 3. Completing manual evaluation for C1 marks C1 Completed, overall still In Progress while C2 is Pending
        manual_svc.evaluate_and_save(
            candidate_id="C1", assessment_name="A", test_name="Formative 1",
            responses=[{"q_no": "Q1", "question": "Q", "response": "ans", "max_marks": 10, "awarded_marks": 8}],
            test_id=tid, facilitator_id="F001", role="facilitator",
        )
        assert repo.get("C1", aid, tid)["evaluation_status"] == "Completed"
        assert repo.get("C2", aid, tid)["evaluation_status"] == "Pending"
        assert summarize_evaluation(aid, tid, ["C1", "C2"], case.service.list_results(), candidate_id="C1")["status"] == "Completed"
        assert summarize_evaluation(aid, tid, ["C1", "C2"], case.service.list_results(), candidate_id="C2")["status"] == "Pending"
        assert summarize_evaluation(aid, tid, ["C1", "C2"], case.service.list_results())["status"] == "In Progress"

        # 6. Persisted In Progress survives page refresh via _workspace_snapshot
        manual_svc.start_evaluation(
            candidate_id="C2", assessment_id=aid, test_id=tid, facilitator_id="F001", role="facilitator"
        )
        refreshed_in_prog = [r["candidate_id"] for r in repo.get_all() if r.get("evaluation_status") == "In Progress"]
        summary_c2 = state_summary(
            selected_assessment_id=aid,
            selected_assessment_name="A",
            selected_evaluation_candidate="Candidate Two (C2)",
            my_assessments=AwaitableValue([{"assessment_id": aid, "name": "A", "test_ids": {"Formative 1": tid}, "assigned_candidates": ["C1", "C2"]}]),
            assessment_evaluation_results={"C1": result("C1", assessment_id=aid, test_id=tid)},
            _workspace_snapshot={"scope": [aid, "A", "Formative 1", ""], "errors": [], "in_progress_by_test": {tid: refreshed_in_prog}},
        )
        assert summary_c2["status"] == "In Progress"

        # Completing C2 completes the entire test
        manual_svc.evaluate_and_save(
            candidate_id="C2", assessment_name="A", test_name="Formative 1",
            responses=[{"q_no": "Q1", "question": "Q", "response": "ans", "max_marks": 10, "awarded_marks": 7}],
            test_id=tid, facilitator_id="F001", role="facilitator",
        )
        assert repo.get("C2", aid, tid)["evaluation_status"] == "Completed"
        assert summarize_evaluation(aid, tid, ["C1", "C2"], case.service.list_results())["status"] == "Completed"
    finally:
        case.doCleanups()


def test_ai_evaluation_lifecycle_persists_in_progress_failed_and_completed():
    import test_ai_evaluation_runs as run_tests
    case = run_tests.RunTests(); case.setUp()
    try:
        aid, tid = case.ids["assessment_id"], case.ids["test_id"]
        repo = _seed_submitted_responses(Path(case.temp.name), aid, tid, "Assessment", "Test", ["C1"])

        run = case.create()
        started = case.service.start(run["run_id"], facilitator_id="F001", role="facilitator")
        assert started["status"] == "running"
        assert repo.get("C1", aid, tid)["evaluation_status"] == "In Progress"

        # Failure must NOT mark Completed
        failed = case.service.finish(run["run_id"], started["execution_token"], error="Model timeout", facilitator_id="F001", role="facilitator")
        assert failed["status"] == "failed"
        assert repo.get("C1", aid, tid)["evaluation_status"] == "In Progress"

        # Restart and complete -> marks Completed
        restarted = case.service.restart(run["run_id"], facilitator_id="F001", role="facilitator")
        started2 = case.service.start(restarted["run_id"], facilitator_id="F001", role="facilitator")
        while True:
            chunk = case.service._next_chunk(started2["run_id"], started2["execution_token"], 10, facilitator_id="F001", role="facilitator")
            if not chunk:
                break
            for q in chunk:
                case.service.checkpoint(started2["run_id"], started2["execution_token"], q["pair_id"], run_tests.result(), facilitator_id="F001", role="facilitator")
        done = case.service.finish(started2["run_id"], started2["execution_token"], facilitator_id="F001", role="facilitator")
        assert done["status"] == "completed"
        assert repo.get("C1", aid, tid)["evaluation_status"] == "Completed"
    finally:
        case.doCleanups()


def test_all_candidates_status_matches_submitted_candidates():
    # 1 of 2 assigned candidates submitted and is evaluated -> Completed
    completed_one_submitted = state_summary(
        selected_evaluation_candidate="All Candidates",
        assessment_evaluation_results={"C1": result("C1")},
        _workspace_snapshot={"scope": ["A", "Assessment", "Formative 1", ""], "errors": [], "submitted_by_test": {"T": ["C1"]}},
    )
    assert completed_one_submitted["status"] == "Completed"

    # When the 2nd candidate also submits and is not yet evaluated -> In Progress
    both_submitted_one_done = state_summary(
        selected_evaluation_candidate="All Candidates",
        assessment_evaluation_results={"C1": result("C1")},
        _workspace_snapshot={"scope": ["A", "Assessment", "Formative 1", ""], "errors": [], "submitted_by_test": {"T": ["C1", "C2"]}},
    )
    assert both_submitted_one_done["status"] == "In Progress"
