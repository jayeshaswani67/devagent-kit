from app.services.rule_engine import analyze_code


def test_eval_detection():

    code = "result = eval(user_input)"

    findings = analyze_code(code)

    assert len(findings) >= 1
    assert findings[0]["severity"] == "high"


def test_clean_code():

    code = "print('Hello World')"

    findings = analyze_code(code)

    assert len(findings) == 0