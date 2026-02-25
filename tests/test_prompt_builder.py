from voice_agent.assistant import VocabularyAssistant


def test_build_request_contains_input_text() -> None:
    original = "book a meeting for tomorrow at 10"
    prompt = VocabularyAssistant._build_request(original)
    assert original in prompt
    assert "voice AI agent" in prompt
