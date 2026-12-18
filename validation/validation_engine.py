"""Run from the project root with python -m validation.validation_engine."""
import argparse
import shutil
import subprocess
import sys
from datetime import datetime,timezone
from pathlib import Path
from xml.etree import ElementTree as ET
from .validation_config import PHASES
from .validation_report import write_reports

def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('--phase',choices=['all',*PHASES],default='all')
    cli.add_argument('--excel',action='store_true',help='Also run read-only Windows Excel automation')
    cli.add_argument('--coverage',action='store_true',help='Measure pytest coverage of the active financial engines')
    args=cli.parse_args()
    timestamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    out=Path('qa')/'validation'/timestamp
    out.mkdir(parents=True,exist_ok=True)
    xml=out/'pytest.xml'
    cmd=[sys.executable,'-m','pytest','-q','--tb=short','-rs','--junitxml='+str(xml)]
    if args.coverage:
        cmd[2:2]=['coverage','run','--source=src,validation,verification','--branch','-m']
    if args.phase!='all':
        cmd.extend('tests/test_'+n+'.py' for n in PHASES[args.phase].split())
    result=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors='replace')
    print(result.stdout,flush=True)
    (out/'pytest.txt').write_text(result.stdout,encoding='utf8')
    cases=[]
    if xml.exists():
        for t in ET.parse(xml).iter('testcase'):
            node=next((n for n in t if n.tag in ('failure','error','skipped')),None)
            cases.append((t.get('classname').split('.')[-1],t.get('name'),
                          node.tag if node is not None else 'passed',
                          node.get('message','') if node is not None else ''))
    native=None
    if args.excel:
        try:
            native=subprocess.run([shutil.which('pwsh') or 'powershell.exe','-NoProfile','-NonInteractive','-File','audit/excel.ps1'],
                capture_output=True,text=True,errors='replace',timeout=240)
            (out/'excel.txt').write_text(native.stdout+native.stderr,encoding='utf8')
            print(native.stdout,native.stderr)
            native=native.returncode==0 and 'Excel checked 40 sheets' in native.stdout and native.stdout.count(' actual ')==5 and native.stdout.count('ledger reconciled')==5
        except (OSError,subprocess.TimeoutExpired) as e:
            (out/'excel.txt').write_text(str(e),encoding='utf8')
            native=False
    failed=bool(result.returncode or native is False or not cases or any(c[2] in ('error','failure') for c in cases))
    if args.phase=='all':
        expected={'test_'+k for phase in PHASES.values() for k in phase.split()}
        failed |= not expected.issubset({c[0] for c in cases if c[2]=='passed'})
    return write_reports(timestamp,args.phase,cases,failed,native,out)

if __name__=='__main__':
    sys.exit(main())
