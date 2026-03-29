import os
import pandas as pd
from parse_logs import parse_log_file

def test_parser():
    df = parse_log_file("logs/sample.log")
    assert not df.empty, "Parser returned empty DataFrame"
    assert "Service" in df.columns, "Missing Service column"
    assert "Severity" in df.columns, "Missing Severity column"