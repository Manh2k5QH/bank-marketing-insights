"""Check portable links, BA traceability and editable report structure; no UI pass is inferred."""
import json
import re
from pathlib import Path
from urllib.parse import unquote
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
EXCLUDE = {'.git', '.venv', '.pbi', '__pycache__', 'node_modules'}

def relevant(path):
    return not EXCLUDE.intersection(path.relative_to(ROOT).parts)

def main():
    broken = []
    files = [p for p in ROOT.rglob('*') if p.is_file() and relevant(p)]
    for path in files:
        if path.suffix == '.md':
            text = path.read_text(encoding='utf-8-sig')
            for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', text):
                target = target.strip().strip('<>')
                if re.match(r'^[a-zA-Z]+:', target) or target.startswith('#'):
                    continue
                target = unquote(target.split('#')[0])
                if target and not (path.parent / target).exists():
                    broken.append((str(path.relative_to(ROOT)), target))
        elif path.suffix == '.json':
            json.loads(path.read_text(encoding='utf-8-sig'))
        elif path.suffix in {'.svg', '.drawio'}:
            ET.parse(path)
    assert not broken, broken
    print('PASS: local Markdown links, JSON and diagram XML')

    brd = (ROOT / '04_requirements/BRD.md').read_text()
    rtm = (ROOT / '04_requirements/RTM.md').read_text()
    registry = (ROOT / '04_requirements/RTM_test_cases_and_UAT.md').read_text()
    requirements = set(re.findall(r'\b(?:FR|NFR)-\d{2}\b', brd))
    assert len(requirements) == 22, sorted(requirements)
    assert requirements <= set(re.findall(r'\b(?:FR|NFR)-\d{2}\b', rtm))
    test_ids = re.findall(r'^\| (TC-\d{2}) \|', registry, re.M)
    assert len(test_ids) == 17 and len(set(test_ids)) == 17, test_ids
    assert set(re.findall(r'TC-\d{2}', rtm)) <= set(test_ids)
    print('PASS: 22 traced requirements and 17 unique registered test cases')

    report = ROOT / '05_power_bi/Bank_Marketing_Insights.Report'
    page_root = report / 'definition/pages'
    pages = json.loads((page_root / 'pages.json').read_text())['pageOrder']
    assert set(pages) == {'overview', 'ranking', 'quality'}
    total_actions = 0
    for page in pages:
        seen = set()
        actions = []
        for file in (page_root / page / 'visuals').glob('*/visual.json'):
            visual = json.loads(file.read_text())
            kind = visual.get('visual', {}).get('visualType')
            pos = visual['position']
            box = (kind,) + tuple(round(pos[k], 2) for k in ('x', 'y', 'width', 'height'))
            assert box not in seen, ('duplicate visual layer', page, box)
            seen.add(box)
            if kind == 'actionButton':
                for obj in visual['visual'].get('visualContainerObjects', {}).get('visualLink', []):
                    props = obj['properties']
                    if props.get('type', {}).get('expr', {}).get('Literal', {}).get('Value') == "'PageNavigation'":
                        dest = props['navigationSection']['expr']['Literal']['Value'].strip("'")
                        assert dest in pages, (page, dest)
                        actions.append(dest)
        assert set(actions) == set(pages), (page, actions)
        total_actions += len(actions)
    report_def = json.loads((report / 'definition/report.json').read_text())
    for package in report_def.get('resourcePackages', []):
        if package.get('type') != 'RegisteredResources':
            continue  # Power BI supplies built-in SharedResources themes.
        for item in package.get('items', []):
            resource = report / 'StaticResources' / package['name'] / item['path']
            assert resource.exists(), ('missing report resource', str(resource))
    relationships = ROOT / '05_power_bi/Bank_Marketing_Insights.SemanticModel/definition/relationships.tmdl'
    assert len(re.findall(r'^relationship ', relationships.read_text(), re.M)) == 3
    print(f'PASS: three pages, {total_actions} valid native navigation actions, unique visual layers, report resources, three model relationships')
    print('Not tested here: native Ctrl+click/read-mode actions, complete multi-select UAT, stakeholder acceptance or live CRM.')

if __name__ == '__main__':
    main()
