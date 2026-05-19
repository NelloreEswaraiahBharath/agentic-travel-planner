from app.tools.budget_tool import calculate_budget

def test_budget():
    result = calculate_budget(5000, 6000, 3)
    assert result["total"] > 0
