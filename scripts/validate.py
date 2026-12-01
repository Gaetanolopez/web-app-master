import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
STATUSES = {'pending','in_progress','review','blocked','done'}
def validate(root=ROOT):
    config, roadmap, progress = [json.loads((root / name).read_text()) for name in ('config.json','roadmap.json','progress.json')]
    if any(d.get('schema_version') != 1 for d in (config, roadmap, progress)):
        raise ValueError('Unsupported schema version')
    tasks = roadmap['tasks']; ids = {t['id'] for t in tasks}; states = progress['tasks']
    if len(ids) != len(tasks) or ids != set(states): raise ValueError('Duplicate or mismatched task IDs')
    deps = {t['id']: t['dependencies'] for t in tasks}
    if config['workflow'].get('mode') == 'private_mvp':
        if 'V01' not in ids or 'T01' not in deps['V01'] or 'V01' not in deps['S01'] or 'S01' not in deps['R01']:
            raise ValueError('Missing production approval gate')
        if states['V01']['status'] == 'done' and config['approvals'].get('production_preparation') is not True:
            raise ValueError('Production preparation not approved')
    def visit(key, trail):
        if key in trail: raise ValueError('Dependency cycle: '+key)
        for dep in deps[key]:
            if dep not in ids: raise ValueError('Unknown dependency: '+dep)
            visit(dep, trail | {key})
    for task in tasks:
        key=task['id']; visit(key,set()); state=states[key]
        if not (root/'prompts'/f"{task['workflow']}.md").is_file(): raise ValueError('Missing prompt')
        if state['status'] not in STATUSES: raise ValueError('Unknown status')
        if state['status']=='done' and (not state['evidence'] or any(states[d]['status']!='done' for d in deps[key])): raise ValueError('Done task missing evidence or prerequisites')
    return [t['id'] for t in tasks if states[t['id']]['status']=='pending' and all(states[d]['status']=='done' for d in deps[t['id']])]
if __name__=='__main__':
    print('Workflow valid. Ready tasks:', ', '.join(validate()) or 'none')
