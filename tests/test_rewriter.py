"""Tests for the LLM Rewriter hypothesis (`argpart.rewriter`)."""
import json

from argpart.rewriter import build_rewriter_messages, parse_rewriter_output, rewriter_schema
from argpart.system import predict


def test_rewriter_messages_schema_and_parsing():
    msgs = build_rewriter_messages("... they are a fraud.", "a fraud", '"Zara is a fraud", says witness Oliver')
    assert msgs[0]["role"] == "system" and msgs[-1]["role"] == "user"
    assert "Canonical phrase: a fraud" in msgs[-1]["content"]
    sch = rewriter_schema()
    assert sch["required"] == ["rewritten"]
    rw, fl = parse_rewriter_output('{"rewritten": "Witness Oliver says that Zara is a fraud."}', "a fraud")
    assert rw == "Witness Oliver says that Zara is a fraud" and fl == []
    bad, fl_bad = parse_rewriter_output("not json", "a fraud")
    assert bad is None and fl_bad == ["invalid_json"]


class MockRewriter:
    def __init__(self, mapping: dict[str, str]):
        self.mapping = mapping

    def generate(self, messages, schemas):
        out = []
        for m in messages:
            c = m[-1]["content"]
            if "Testimony: " not in c:
                out.append(json.dumps({"line": 0}))
                continue
            line = c.split("Testimony: ", 1)[1].strip()
            out.append(json.dumps({"rewritten": self.mapping[line]}))
        return out


def test_rewriter_mode_end_to_end_quotes_trust_and_synonyms():
    body = (
        "The following is a reasoning puzzle. Witnesses should always be believed\n"
        "unless there is believable testimony that they are a faker. Now consider the\nfollowing facts:\n\n"
        '"the sky is blue", says witness a\n'
        '"a is mendacious", says witness Is\n'
        "Witness The says they trust a\n\n"
    )
    row = {
        "id": "rw-1",
        "binary_prompt": body + "Final question: can it be believed that the sky is blue?",
        "multi_label_prompt": body + "Final question: which witnesses can be believed?",
    }
    mapping = {
        '"the sky is blue", says witness a': "Witness a says that the sky is blue",
        '"a is mendacious", says witness Is': "Witness Is says that a is a faker",
        "Witness The says they trust a": "Witness The says they trust a",
    }
    (p,) = predict([row], mode="rewriter", engine=MockRewriter(mapping))
    assert p.route == "rewriter"
    assert p.binary == "no"
    assert sorted(p.multi_label) == ["Is", "The"]
    stats = p.graph["rewriter_stats"]
    assert stats["parse_failures"] == 0 and stats["name_drift"] == 0
    assert stats["fact_drift"] is False and stats["pure_parser_binary"] == "no"


def test_rewriter_tracks_parse_failure_name_drift_and_fact_drift():
    body = (
        "The following is a reasoning puzzle. Witnesses should always be believed\n"
        "unless there is believable testimony that they are wimuc. Now consider the\nfollowing facts:\n\n"
        "Witness xrizku says that gohdxwst\n"
        "Witness gdzomh says that xrizku is wimuc\n\n"
    )
    row = {
        "id": "rw-drift",
        "binary_prompt": body + "Final question: can it be believed that gohdxwst?",
        "multi_label_prompt": body + "Final question: which witnesses can be believed?",
    }
    mapping = {
        # Capitalized lowercase name -> name_drift AND changed fact wording -> fact_drift!
        "Witness xrizku says that gohdxwst": "Witness Xrizku says that gohdxwst happened",
        "Witness gdzomh says that xrizku is wimuc": "broken unparseable output",
    }
    (p,) = predict([row], mode="rewriter", engine=MockRewriter(mapping))
    stats = p.graph["rewriter_stats"]
    assert stats["parse_failures"] == 1
    assert stats["name_drift"] >= 1
    assert stats["fact_drift"] is True
    assert {"rewriter_parse_failure", "rewriter_name_drift", "rewriter_fact_drift"} <= set(p.flags)
