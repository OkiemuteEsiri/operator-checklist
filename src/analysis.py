"""Checks an offline exercise handover against time-bound approvals, required safeguards and an explicit stop condition."""
from .core import InputError, boolean, require_object, rows, text, timestamp, unique

MANDATORY = {'scope-reviewed', 'contact-confirmed', 'isolation-verified', 'logging-reviewed', 'rollback-reviewed'}


def assess(data):
    require_object(data, {'authorization', 'requested', 'evaluated_at', 'stop_active', 'checks'}, 'checklist')
    auth = require_object(data['authorization'], {'ref', 'valid_from', 'valid_until', 'allowed'}, 'authorization')
    ref = text(auth['ref'], 'authorization reference')
    start = timestamp(auth['valid_from'], 'start')
    end = timestamp(auth['valid_until'], 'end')
    now = timestamp(data['evaluated_at'], 'evaluation time')
    if start >= end:
        raise InputError('authorization: start must precede end')
    allowed, requested = set(), set()
    for label in rows(auth['allowed'], 'allowed scenarios'):
        unique(label, allowed, 'allowed scenario')
    for label in rows(data['requested'], 'requested scenarios'):
        unique(label, requested, 'requested scenario')
    blockers = []
    if not start <= now < end:
        blockers.append('authorization_inactive')
    if not requested.issubset(allowed):
        blockers.append('scenario_outside_scope')
    if boolean(data['stop_active'], 'stop active'):
        blockers.append('stop_condition_active')
    seen, evidence_seen, failed = set(), set(), set()
    for check in rows(data['checks'], 'safety checks'):
        require_object(check, {'id', 'passed', 'evidence_id'}, 'check')
        check_id = unique(check['id'], seen, 'check ID')
        if check_id not in MANDATORY:
            raise InputError(f'unknown check: {check_id}')
        passed = boolean(check['passed'], 'passed')
        if passed:
            unique(check['evidence_id'], evidence_seen, 'evidence reference')
        else:
            failed.add(check_id)
            if check['evidence_id'] is not None:
                text(check['evidence_id'], 'failed evidence')
    blockers.extend(f'check_missing:{c}' for c in sorted(MANDATORY - seen))
    blockers.extend(f'check_failed:{c}' for c in sorted(failed))
    return {'mode': 'synthetic-offline', 'authorization_ref': ref,
            'decision': 'no_go' if blockers else 'ready_for_human_review',
            'blockers': blockers, 'required_checks': len(MANDATORY), 'passed_checks': len(seen - failed),
            'notice': 'Human authorization and live safety procedures are still required.'}
