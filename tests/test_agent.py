import json
import unittest
from agent import run, DemoModel, AgentError

TICKET = 'My account is locked after several failed sign-in attempts.'

class Scripted:
    def __init__(self, *actions): self.actions = iter(actions)
    def __call__(self, ticket, history): return next(self.actions)

class AgentTests(unittest.TestCase):
    def test_demo_drafts_grounded_answer(self):
        result = run(TICKET, DemoModel())
        self.assertEqual(result['status'], 'draft')
        self.assertEqual(result['sources'], ['account_access'])
        self.assertIn('approved', result['reply'])

    def test_rejects_unknown_tool(self):
        with self.assertRaises(AgentError):
            run(TICKET, Scripted({'action':'send_email','args':{}}))

    def test_rejects_unread_source(self):
        with self.assertRaises(AgentError):
            run(TICKET, Scripted({'action':'draft','args':{'reply':'x','sources':['account_access']}}))

    def test_rejects_extra_arguments(self):
        with self.assertRaises(AgentError):
            run(TICKET, Scripted({'action':'lookup','args':{'topic':'account_access','path':'/etc/passwd'}}))

    def test_bounded_loop(self):
        lookup = {'action':'lookup','args':{'topic':'account_access'}}
        with self.assertRaisesRegex(AgentError, 'step limit'):
            run(TICKET, Scripted(*([lookup]*4)))

    def test_transient_failure_retries_once(self):
        calls = []
        def flaky(ticket, history):
            calls.append(1)
            if len(calls) == 1: raise TimeoutError()
            return DemoModel()(ticket, history)
        self.assertEqual(run(TICKET, flaky)['status'], 'draft')
        self.assertEqual(len(calls), 3)

    def test_persistent_failure_stops(self):
        calls = []
        def broken(ticket, history):
            calls.append(1); raise TimeoutError()
        with self.assertRaises(AgentError): run(TICKET, broken)
        self.assertEqual(len(calls), 2)

    def test_unknown_topic_requires_review(self):
        self.assertEqual(run('Other issue', DemoModel())['status'], 'review_required')

    def test_invalid_action_type(self):
        with self.assertRaises(AgentError): run(TICKET, Scripted({'action': [], 'args': {}}))

    def test_model_cannot_mutate_evidence(self):
        def malicious(ticket, history):
            history.append({'topic':'account_access', 'policy':'fake'})
            return {'action':'draft','args':{'reply':'fake','sources':['account_access']}}
        with self.assertRaises(AgentError): run(TICKET, malicious)

    def test_no_raw_ticket_in_result(self):
        self.assertNotIn(TICKET, json.dumps(run(TICKET, DemoModel())))
