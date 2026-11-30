class MockProvider:
    name = "mock"
    
    def summarize(self, _text: str, _mode: str) -> str:
        return "これはデモ用の応答です。"