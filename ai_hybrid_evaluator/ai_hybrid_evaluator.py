"""Main entry point — registers every page and route."""

import reflex as rx

from ai_hybrid_evaluator.pages.home import home_page
from ai_hybrid_evaluator.pages.auth.login import login_page
from ai_hybrid_evaluator.pages.auth.signup import signup_page
from ai_hybrid_evaluator.pages.admin.dashboard import admin_dashboard_page
from ai_hybrid_evaluator.pages.admin.facilitators import facilitators_page
from ai_hybrid_evaluator.pages.admin.candidates import candidates_page
from ai_hybrid_evaluator.pages.admin.assessments import assessments_page
from ai_hybrid_evaluator.pages.admin.reports import reports_page
from ai_hybrid_evaluator.pages.admin.settings import SettingsState, settings_page
from ai_hybrid_evaluator.pages.admin.feedback import admin_feedback_page
from ai_hybrid_evaluator.state.admin_state import AdminFeedbackState, AdminState
from ai_hybrid_evaluator.theme import FONT_STYLESHEETS
from ai_hybrid_evaluator.pages.auth.facilitator_login import facilitator_login_page
from ai_hybrid_evaluator.pages.facilitator.dashboard import facilitator_dashboard_page
from ai_hybrid_evaluator.pages.facilitator.assessments import facilitator_assessments_page
from ai_hybrid_evaluator.pages.facilitator.assessment_workspace import assessment_workspace_page
from ai_hybrid_evaluator.pages.facilitator.profile import facilitator_profile_page
from ai_hybrid_evaluator.pages.facilitator.feedback import facilitator_feedback_page
from ai_hybrid_evaluator.state.facilitator_state import FacilitatorProfileState, FacilitatorState
from ai_hybrid_evaluator.state.candidate_state import CandidateState, CandidateProfileState
from ai_hybrid_evaluator.state.auth_state import AuthState
from ai_hybrid_evaluator.pages.candidate.candidate_login import candidate_login_page
from ai_hybrid_evaluator.pages.candidate.dashboard import candidate_dashboard_page
from ai_hybrid_evaluator.pages.candidate.assessments import candidate_assessments_page
from ai_hybrid_evaluator.pages.candidate.candidate_test import candidate_test_page
from ai_hybrid_evaluator.pages.candidate.profile import candidate_profile_page
from ai_hybrid_evaluator.pages.candidate.results import candidate_results_page

app = rx.App(
    stylesheets=FONT_STYLESHEETS + ["/responsive.css"],
)

app.add_page(home_page, route="/", title="Gen AI Hybrid Evaluator")

# Admin Routes

app.add_page(login_page, route="/signin", title="Sign In", on_load=AuthState.on_signin_page_load)
app.add_page(signup_page, route="/signup", title="Sign Up")
app.add_page(
    admin_dashboard_page,
    route="/admin/dashboard",
    title="Admin Dashboard",
    on_load=[
        AuthState.require_admin_session,
        AdminState.load_persisted_assessments_async,
    ],
)

app.add_page(
facilitators_page,
route="/admin/facilitators",
title="Facilitators",
on_load=[
    AuthState.require_admin_session,
    AdminState.load_persisted_facilitators,
],
)

app.add_page(
candidates_page,
route="/admin/candidates",
title="Candidates",
on_load=[
    AuthState.require_admin_session,
    AdminState.load_persisted_candidates,
],
)

app.add_page(
assessments_page,
route="/admin/assessments",
title="Assessments",
on_load=[
    AuthState.require_admin_session,
    AdminState.load_assessments_page_data,
],
)

app.add_page(
    reports_page,
    route="/admin/reports",
    title="Reports",
    on_load=AuthState.require_admin_session,
)

app.add_page(
settings_page,
route="/admin/settings",
title="Settings",
on_load=[
    AuthState.require_admin_session,
    SettingsState.on_page_load,
],
)

app.add_page(
admin_feedback_page,
route="/admin/feedback",
title="Feedback Management",
on_load=[
    AuthState.require_admin_session,
    AdminFeedbackState.on_load,
],
)

# Facilitator Routes

app.add_page(
facilitator_login_page,
route="/facilitator/signin",
title="Facilitator Sign In",
)

app.add_page(
facilitator_dashboard_page,
route="/facilitator/dashboard",
title="Facilitator Dashboard",
on_load=FacilitatorState.load_persisted_assessment_workspace,
)

app.add_page(
facilitator_assessments_page,
route="/facilitator/assessments",
title="My Assessments",
on_load=FacilitatorState.load_persisted_assessment_workspace,
)

app.add_page(
assessment_workspace_page,
route="/facilitator/assessment",
title="Assessment Workspace",
on_load=[
FacilitatorState.load_persisted_assessment_workspace,
FacilitatorState.refresh_workspace_snapshot,
],
)

app.add_page(
facilitator_feedback_page,
route="/facilitator/feedback",
title="Feedback",
on_load=FacilitatorState.on_feedback_page_load,
)

app.add_page(
facilitator_profile_page,
route="/facilitator/profile",
title="My Profile",
on_load=FacilitatorProfileState.load_profile,
)

# Candidate Routes

app.add_page(
candidate_login_page,
route="/candidate/login",
title="Candidate Sign In",
)

app.add_page(
candidate_login_page,
route="/candidate/signin",
title="Candidate Sign In",
)

app.add_page(
    candidate_dashboard_page,
    route="/candidate/dashboard",
    title="Candidate Dashboard",
    on_load=[
        AdminState.load_persisted_assessments_for_candidate_async,
        CandidateState.on_dashboard_load,
    ],
)

app.add_page(
    candidate_assessments_page,
    route="/candidate/assessments",
    title="My Assessments",
    on_load=[
        AdminState.load_persisted_assessments_for_candidate_async,
        CandidateState.on_dashboard_load,
    ],
)

app.add_page(
candidate_profile_page,
route="/candidate/profile",
title="My Profile",
on_load=CandidateProfileState.load_profile,
)

app.add_page(
candidate_test_page,
route="/candidate/test",
title="Test Environment",
on_load=[
AdminState.load_persisted_assessments_for_candidate_async,
CandidateState.on_test_page_load,
],
)

app.add_page(
candidate_results_page,
route="/candidate/results",
title="My Results",
)
