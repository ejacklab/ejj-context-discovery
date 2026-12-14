"""Single-coordinator simulation. State is trusted independently of candidates."""
from copy import deepcopy


def route(phase, *, returns, lookups, reviewer=True, omission=False,
          needs_read=False, graph_error=False, lead=False, choice=False, limit=False):
    """Available counters exclude reservations. A lead is an unverified possibility."""
    if phase not in ('coverage', 'final') or min(returns, lookups) < 0:
        raise ValueError('invalid phase or allowance')
    if not reviewer:
        return 'STOP'  # coordinator failure only
    if omission:
        return 'DISCOVER' if returns and (lookups or not needs_read) else 'STOP'
    if lead and returns and lookups:
        return 'DISCOVER'
    if phase == 'coverage':
        if graph_error:
            raise ValueError('no graph yet')
        return 'FORWARD'
    if graph_error:
        return 'REVISE' if returns else 'STOP'
    if choice:
        return 'ASK'
    return 'LIMITED' if limit or lead else 'RELEASE'


class Ledger:
    def __init__(self, case_id, max_lookups, max_returns):
        self.case_id = case_id
        self.limits = {'lookup': max_lookups, 'return': max_returns}
        self.attempts = {}
        self.sent = []
        self.events = []

    def available(self, kind):
        return self.limits[kind] - sum(
            a['kind'] == kind and a['state'] != 'cancelled'
            for a in self.attempts.values())

    def reserve(self, key, kind, revision, task):
        if not key or key in self.attempts or self.available(kind) <= 0:
            raise ValueError('duplicate or exhausted')
        self.attempts[key] = dict(kind=kind, revision=revision,
                                  task=deepcopy(task), state='reserved')
        self.events.append((key, 'reserved'))

    def transition(self, key, state, result=None):
        a = self.attempts[key]
        legal = {'reserved': ('sent', 'cancelled'),
                 'sent': ('done', 'rejected', 'interrupted'),
                 'interrupted': ('lost',)}
        if state not in legal.get(a['state'], ()):
            raise ValueError('late, duplicate or invalid transition')
        if state == 'sent':
            self.sent.append(key)
        if a['kind'] == 'lookup' and state in ('done', 'rejected', 'lost'):
            if state == 'done' and result not in ('found','partial','no_match','unavailable','denied'):
                raise ValueError('missing lookup outcome')
            a['lookup'] = dict(a['task'], result=result if state == 'done' else 'unavailable')
            if state != 'done':
                a['lookup']['note'] = state + ': no reliable result'
        a['state'] = state
        self.events.append((key, state))

    def validate_checkpoint(self, case):
        if case['caseId'] != self.case_id:
            raise ValueError('wrong inquiry')
        rows = [self.attempts[k] for k in self.sent]
        if any(a['state'] in ('reserved','sent','interrupted') or
               a['revision'] > case['revision'] for a in self.attempts.values()):
            raise ValueError('unreconciled or older checkpoint')
        expected = dict(maxLookups=self.limits['lookup'], maxReturns=self.limits['return'],
                        returnsUsed=sum(a['kind'] == 'return' for a in rows))
        if case['budget'] != expected:
            raise ValueError('budget mismatch')
        if case['lookups'] != [a['lookup'] for a in rows if a['kind'] == 'lookup']:
            raise ValueError('dispatch history mismatch')
