import subprocess, os

def test_runs():
    assert os.path.exists('sample.csv')
    subprocess.check_call(['python', 'etl.py', 'sample.csv'])
