"""Offline Probe-09 evidence parser. No hardware, build or source actions.

Requires root-created TABLET_ARCHIVE_IDENTITY.json before execution. All outputs
are exclusive-created; unexpected experiment outcomes are recorded, not asserted.
Only integrity/path checks fail closed. Captured *_ns, never printk timestamps,
order the observations. Read the new source's fine/control/expansion contract.
"""
from pathlib import Path, PurePosixPath
import argparse
import hashlib
import json
import re
import shutil
import statistics
import tarfile

OVERFLOW = 0x44440000
ACTIVE_START_LINE = 16


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def fields(line):
    return dict(re.findall(r'(\w+)=([^\s]+)', line))


def number(mapping, key, base=10):
    try:
        return int(mapping[key], base)
    except (KeyError, TypeError, ValueError):
        return None


def stats_ns(values):
    if not values:
        return {'count': 0, 'min_ns': None, 'median_ns': None, 'max_ns': None}
    return {'count': len(values), 'min_ns': min(values),
            'median_ns': statistics.median(values), 'max_ns': max(values),
            'min_us': min(values) / 1000, 'median_us': statistics.median(values) / 1000,
            'max_us': max(values) / 1000}


def duration(record, start, end):
    a, b = number(record, start), number(record, end)
    return b - a if a is not None and b is not None and b >= a else None


def extract_regular_archive(archive, destination):
    """Reject escaping names, duplicates, links and special files before writing."""
    if destination.exists():
        raise FileExistsError('Refuse to reuse extracted evidence directory: ' + str(destination))
    with tarfile.open(archive, 'r:*') as bundle:
        members = bundle.getmembers()
        seen = set()
        total = 0
        if len(members) > 20000:
            raise ValueError('Unreasonable archive member count')
        for member in members:
            name = PurePosixPath(member.name)
            if (not member.name or name.is_absolute() or '..' in name.parts or
                    '\\' in member.name or ':' in member.name or '\0' in member.name or
                    str(name) in ('', '.') or not (member.isdir() or member.isfile())):
                raise ValueError('Unsafe/non-regular archive member: ' + repr(member.name))
            if str(name) in seen:
                raise ValueError('Duplicate archive path: ' + member.name)
            seen.add(str(name))
            total += member.size if member.isfile() else 0
            if total > 1024 ** 3:
                raise ValueError('Unreasonable archive expanded size')
        # A file must never act as another member's parent, even if ordered later.
        files = {str(PurePosixPath(m.name)) for m in members if m.isfile()}
        for member in members:
            for parent in PurePosixPath(member.name).parents:
                if str(parent) in files:
                    raise ValueError('Archive file/parent collision: ' + member.name)
        destination.mkdir()
        for member in members:
            target = destination.joinpath(*PurePosixPath(member.name).parts)
            if not target.resolve().is_relative_to(destination.resolve()):
                raise ValueError('Archive path escaped destination')
            if member.isdir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with bundle.extractfile(member) as source, target.open('xb') as output:
                    shutil.copyfileobj(source, output)
    return {'members': len(members), 'regular_files': len(files), 'regular_bytes': total}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, default=Path('outputs/native-stage-b-09'))
    parser.add_argument('--identity', type=Path)
    parser.add_argument('--package-identities', type=Path,
                        default=Path('outputs/dsi-video-build-10/package-identities.json'))
    args = parser.parse_args()
    run = args.run
    identity_path = args.identity or run / 'TABLET_ARCHIVE_IDENTITY.json'
    identity = json.loads(identity_path.read_text())
    expected = identity.get('sha256', identity.get('tablet_archive_sha256'))
    if not isinstance(expected, str) or not re.fullmatch('[0-9a-fA-F]{64}', expected):
        raise ValueError('Archive identity must contain full exact sha256/tablet_archive_sha256')
    archive = run / 'tablet-state.tar.gz'
    actual = sha(archive)
    if actual != expected.lower():
        raise ValueError('Tablet archive SHA256 mismatch; refuse extraction')
    output_names = ['metrics-final.json', 'dmesg.txt', 'TBX505X_TRACE-all.txt',
                    'TBX505X_TRACE-probe10-complete.txt', 'DECISIVE_TRACE_LINES-final.txt',
                    'PROBE10_TRACE_CONTEXT.txt', 'FIFO_OBSERVATIONS.json',
                    'PANEL_COMMAND_RESULTS.json']
    for name in output_names:
        if (run / name).exists():
            raise FileExistsError('Refuse output overwrite: ' + str(run / name))
    destination = run / 'tablet-state-unpacked'
    archive_inventory = extract_regular_archive(archive, destination)
    state = destination / 'state' / run.name
    warnings = []
    if not state.is_dir():
        raise ValueError('Archive missing expected state directory: ' + str(state))
    live_path = run / 'kernel-live.log'
    live_bytes = live_path.read_bytes()
    live_sha = hashlib.sha256(live_bytes).hexdigest()
    live = live_bytes.decode('utf-8', errors='replace')
    dmesg_path = state / 'final-post-probe' / 'dmesg.txt'
    full = dmesg_path.read_text(errors='replace') if dmesg_path.exists() else ''
    if not full:
        warnings.append('Final dmesg missing/empty; continuous host stream is primary')
    live_lines = live.splitlines()
    raw = [line for line in live_lines if 'TBX505X_TRACE:' in line]
    p9 = [line for line in raw if re.search(r'TBX505X_TRACE:\s+probe=10(?:\s|$)', line)]

    def stage(name):
        return [fields(line) for line in p9 if fields(line).get('stage') == name]

    fine = stage('fine_sample')
    mini = stage('clean_control')
    samples = stage('video_sample')
    windows = stage('expanded_window')
    window_by_order = {number(item, 'order'): item for item in windows}
    controls = stage('video_control')
    controls_by_order = {number(item, 'order'): item for item in controls}
    lanes = stage('video_lane')
    lanes_by_order = {number(item, 'order'): item for item in lanes}
    begins, ends, summaries = stage('video_buffer_begin'), stage('video_buffer_end'), stage('fine_summary')
    for label, rows in [('video_buffer_begin', begins), ('video_buffer_end', ends), ('fine_summary', summaries)]:
        if len(rows) != 1:
            warnings.append(f'{label}: observed {len(rows)}, expected one diagnostic lifecycle')
    orders = sorted({number(item, 'order') for item in fine + samples if number(item, 'order') is not None})
    if orders and orders != list(range(orders[0], orders[-1] + 1)):
        warnings.append('Visible record orders have gaps; do not claim complete capture')
    if begins and ends and begins[0].get('records') != ends[0].get('records'):
        warnings.append('Diagnostic buffer begin/end record counts differ')
    if summaries and number(summaries[0], 'records') != len(fine):
        warnings.append('Declared fine record count differs from visible fine lines')

    observations = []

    def observe(item, source, value_key, time_key, coordinates, valid_key='valid', clear_key='clear_ops'):
        value, timestamp = number(item, value_key, 16), number(item, time_key)
        if item.get(valid_key) != '1' or value is None or timestamp is None or timestamp <= 0:
            return
        observations.append({'source': source, 'order': number(item, 'order'),
                             'timestamp_ns': timestamp, 'fifo_raw': item[value_key],
                             'overflow_raw': hex(value & OVERFLOW),
                             'overflow_lanes': [n for n in range(4) if value & (1 << (18 + 4*n))],
                             'overflow': bool(value & OVERFLOW),
                             'clear_ops': number(item, clear_key), **coordinates})

    for item in fine:
        # frame_cached is an assignment, NOT an independent second MMIO read.
        observe(item, 'fine_fifo', 'fifo', 'fifo_ns',
                {'frame': number(item, 'frame'), 'line': number(item, 'line'),
                 'line_end': number(item, 'line_end'), 'frame_end': None,
                 'frame_cached': number(item, 'frame_cached'),
                 'coordinate_evidence': 'frame once; line before/after FIFO; frame_cached not reread'})
    for item in mini:
        # Use this control's own coordinates/time, never its parent fine line.
        observe(item, 'clean_control_fifo_after', 'fifo_after', 'fifo_after_ns',
                {'frame': number(item, 'frame_end'), 'line': number(item, 'line'),
                 'line_end': number(item, 'line_end'), 'frame_end': number(item, 'frame_end'),
                 'coordinate_evidence': 'control own line bracket; frame only read at control end'},
                valid_key='fifo_valid', clear_key='clear_ops_after')
    timeout_observations = []
    for item in samples:
        order = number(item, 'order')
        coordinates_source = window_by_order.get(order, item)
        coordinates = {key: number(coordinates_source, key) for key in ['frame', 'line', 'frame_end', 'line_end']}
        coordinates['coordinate_evidence'] = ('expanded_window authoritative; video_sample repeats original fine coordinates'
                                              if order in window_by_order else 'coarse full-read coordinate bracket')
        for index in (1, 2):
            observe(item, f'video_fifo{index}', f'fifo{index}', f'f{index}_ns', coordinates)
            value, timestamp = number(item, f'timeout{index}', 16), number(item, f't{index}_ns')
            if item.get('valid') == '1' and value is not None and timestamp is not None and timestamp > 0:
                timeout_observations.append({'source': f'video_timeout{index}', 'order': order,
                                             'timestamp_ns': timestamp, 'raw': item[f'timeout{index}'],
                                             'hs_timeout': bool(value & 1), 'clear_ops': number(item, 'clear_ops'),
                                             **coordinates})
    observations.sort(key=lambda item: (item['timestamp_ns'], item['source']))
    timeout_observations.sort(key=lambda item: item['timestamp_ns'])
    first = next((item for item in observations if item['overflow']), None)
    clean_candidates = [item for item in observations if not item['overflow'] and
                        first is not None and item['timestamp_ns'] < first['timestamp_ns']]
    last = clean_candidates[-1] if clean_candidates else None
    interval = [item for item in observations if last and first and
                last['timestamp_ns'] <= item['timestamp_ns'] <= first['timestamp_ns']]
    guard = bool(last and first and last['clear_ops'] is not None and
                 first['clear_ops'] == last['clear_ops'] and
                 all(item['clear_ops'] == last['clear_ops'] for item in interval))
    onset = [last['timestamp_ns'], first['timestamp_ns']] if guard else None
    if first and not guard:
        warnings.append('Overflow observed, but no clean-to-fault interval with constant known clear_ops; onset unbounded')
    first_timeout = next((item for item in timeout_observations if item['hs_timeout']), None)
    timeout_clean = [item for item in timeout_observations if first_timeout and not item['hs_timeout'] and
                     item['timestamp_ns'] < first_timeout['timestamp_ns']]
    last_timeout_clean = timeout_clean[-1] if timeout_clean else None
    timeout_guard = bool(last_timeout_clean and first_timeout and
                         last_timeout_clean['clear_ops'] is not None and
                         last_timeout_clean['clear_ops'] == first_timeout['clear_ops'])
    timeout_onset = [last_timeout_clean['timestamp_ns'], first_timeout['timestamp_ns']] if timeout_guard else None

    fault_location = 'UNKNOWN'
    if guard and last['frame'] == first['frame'] == 1:
        coords = [last['line'], last['line_end'], first['line'], first['line_end']]
        if all(value is not None for value in coords):
            if max(coords) < ACTIVE_START_LINE:
                fault_location = 'BEFORE_ACTIVE'
            elif min(coords) == max(coords) == ACTIVE_START_LINE:
                fault_location = 'FIRST_ACTIVE_LINE'
            elif min(coords) == max(coords) == ACTIVE_START_LINE + 1:
                fault_location = 'SECOND_ACTIVE_LINE'
            elif min(coords) > ACTIVE_START_LINE + 1:
                fault_location = 'OTHER'
    fine_costs = [value for item in fine if (value := duration(item, 'begin_ns', 'fine_end_ns')) is not None]
    mini_costs = [value for item in mini if (value := duration(item, 'begin_ns', 'end_ns')) is not None]
    expanded_costs = [value for item in windows if (value := duration(item, 'begin_ns', 'end_ns')) is not None]
    if summaries and fine_costs and number(summaries[0], 'max_read_ns') != max(fine_costs):
        warnings.append('Computed fine maximum differs from emitted prefix max_read_ns')
    fault_order = first['order'] if first else None
    fault_control = controls_by_order.get(fault_order)
    fault_lanes = lanes_by_order.get(fault_order)
    fault_video = next((item for item in samples if number(item, 'order') == fault_order), None)
    mdp = 'INCONCLUSIVE'
    nearest_clean_controls = [item for item in mini if number(item, 'fifo_after_ns') is not None and first and
                             number(item, 'fifo_after_ns') < first['timestamp_ns'] and item.get('fifo_valid') == '1' and
                             number(item, 'clear_ops_after') == first['clear_ops'] and number(item, 'frame_end') == first['frame'] and
                             not ((number(item, 'fifo_after', 16) or 0) & OVERFLOW)]
    control_before = max(nearest_clean_controls, key=lambda item: number(item, 'fifo_after_ns')) if nearest_clean_controls else None
    if fault_control and fault_lanes:
        healthy = (number(fault_control, 'timing', 16) == 1 and number(fault_control, 'ctl_flush', 16) == 0 and
                   number(fault_lanes, 'underruns') == 0 and (number(fault_control, 'src_addr', 16) or 0) > 0 and
                   (number(fault_control, 'src_stride', 16) or 0) > 0)
        unchanged = bool(control_before and all(fault_control.get(key) == control_before.get(key)
                                               for key in ['src_addr', 'src_stride', 'ctl_top', 'ctl_flush']))
        mdp = 'YES' if healthy and unchanged else 'NO' if not healthy else 'INCONCLUSIVE'
    packetizer = 'UNKNOWN'
    if fault_video:
        ctrl, status = number(fault_video, 'ctrl', 16), number(fault_video, 'status', 16)
        if ctrl is not None and status is not None:
            if (ctrl & 3) == 3 and (status & 8):
                packetizer = 'ACTIVE_BUT_PROGRESS_UNKNOWN'
            elif not (ctrl & 3) and not (status & 8):
                packetizer = 'NOT_STARTED'

    commands = []
    for line in raw:
        match = re.search(r'dsi0 seq=(\d+) stage=packet_result\b', line)
        if match:
            item = fields(line)
            commands.append({'seq': int(match[1]), 'type': item.get('type'),
                             'success': number(item, 'success'), 'raw': line})
    panel = [item for item in commands if 1 <= item['seq'] <= 209]
    success_sequences = sorted({item['seq'] for item in panel if item['success'] == 1})
    failure_sequences = sorted({item['seq'] for item in panel if item['success'] != 1})
    missing_sequences = sorted(set(range(1, 210)) - {item['seq'] for item in panel})
    module_rcs = {}
    for name in ['ubwc_config', 'panel_inx_ili9881c_800p', 'msm-insmod']:
        receipt = state / (name + '.rc')
        module_rcs[name] = receipt.read_text().strip() if receipt.exists() else None
    boot_path = state / 'expected-boot-id'
    boot_id = boot_path.read_text().strip() if boot_path.exists() else None
    identities = json.loads(args.package_identities.read_text())
    actual_msm = sha(Path('outputs/display-probe-10/payload/modules/msm.ko'))
    actual_package = sha(Path('outputs/display-probe-10.tar.gz'))
    if actual_msm != identities.get('MSM_SHA256') or actual_package != identities.get('PACKAGE_SHA256'):
        raise ValueError('Probe-09 actual package/MSM identity mismatch')
    fb_json = []
    for path in sorted(run.glob('*fb*.txt')):
        for line in path.read_text(errors='replace').splitlines():
            match = re.match(r'([A-Z0-9_]*FB_JSON)=(.*)', line)
            if match:
                try:
                    fb_json.append({'file': path.name, 'marker': match[1], 'data': json.loads(match[2])})
                except json.JSONDecodeError:
                    warnings.append('Unparseable framebuffer JSON in ' + path.name)
    early_fb = [fields(line) for line in raw if fields(line).get('stage') == 'fb_sample']
    screen_path = run / 'SCREEN_OBSERVATION.md'
    screen = screen_path.read_text() if screen_path.exists() else None
    coarse = [item for item in samples if item.get('trigger') == '3']
    spacing = [number(b, 'begin_ns') - number(a, 'begin_ns') for a, b in zip(coarse, coarse[1:])
               if number(a, 'begin_ns') is not None and number(b, 'begin_ns') is not None]
    metrics = {
        'boot_id': boot_id, 'package_identities': identities, 'msm_sha256_actual': actual_msm,
        'package_sha256_actual': actual_package, 'module_rcs': module_rcs,
        'tablet_archive_sha256': actual, 'archive_inventory': archive_inventory,
        'kernel_stream_sha256_at_analysis': live_sha, 'trace_lines_live': len(raw),
        'trace_lines_dmesg': sum('TBX505X_TRACE:' in line for line in full.splitlines()),
        'probe09_trace_lines': len(p9), 'probe09_lines_missing_dmesg': sum(line.split('TBX505X_TRACE:', 1)[1] not in full for line in p9),
        'video_buffer_begin': begins, 'video_buffer_end': ends, 'fine_summary': summaries,
        'fine_samples': fine, 'clean_controls': mini, 'expanded_windows': windows,
        'video_samples': samples, 'video_controls': controls, 'video_lanes': lanes,
        'fifo_observations': observations, 'last_clean': last, 'first_overflow': first,
        'onset_clear_ops_guard': guard, 'overflow_onset_bound_ns': onset,
        'overflow_onset_width_us': (onset[1] - onset[0]) / 1000 if onset else None,
        'programmed_active_start_line': ACTIVE_START_LINE, 'fault_location_onset': fault_location,
        'fault_location_note': 'Classifies the full bounded onset interval, not just the first observed fault. No horizontal active-payload position/counter is available.',
        'fine_capture_cost': stats_ns(fine_costs), 'mini_control_cost': stats_ns(mini_costs),
        'expanded_capture_cost': stats_ns(expanded_costs), 'coarse_spacing': stats_ns(spacing),
        'timeout_observations': timeout_observations, 'timeout_last_clean': last_timeout_clean,
        'timeout_first_observed': first_timeout, 'timeout_onset_bound_ns': timeout_onset,
        'minimum_overflow_before_timeout_us': (timeout_onset[0] - first['timestamp_ns']) / 1000 if timeout_onset and first else None,
        'first_overflow_expanded_control': fault_control, 'first_overflow_expanded_lane': fault_lanes,
        'first_overflow_expanded_video': fault_video, 'nearest_clean_upstream_control': control_before,
        'panel_commands': {'observed_rows': len(panel), 'success_unique_count': len(success_sequences),
                           'success_sequences': success_sequences, 'failure_sequences': failure_sequences,
                           'missing_sequences': missing_sequences,
                           'all_209_observed_successfully': len(success_sequences) == 209 and not failure_sequences},
        'framebuffer_early': early_fb, 'framebuffer_readonly_json': fb_json, 'screen_observation': screen,
        'result_observations': {'PACKETIZER': packetizer, 'PACKETIZER_PROGRESS': 'PROGRESS_UNOBSERVABLE',
                                'CLOCK_LANE': 'UNKNOWN', 'DATA_LANES': 'UNKNOWN',
                                'OVERFLOW_ORDER': 'same-sample-within-resolution' if first and len(first['overflow_lanes']) == 4 else
                                                  'subset-first-visible' if first else 'unknown',
                                'MDP': mdp, 'CURRENT_RATE': 'inconclusive; actual serial drain window unmeasured',
                                'NEXT_DECISION': 'requires reviewed hardware and conditional bandwidth evidence; parser does not select a behavioral fix'},
        'warnings': warnings,
        'notes': ['Capture timestamps are read completions, not physical event timestamps.',
                  'frame_cached is not a second frame read; mini and expansion use their own coordinate brackets.',
                  'Expanded control/state is later than detection; no electrical simultaneity claim.',
                  'Reported timer overruns, actual visible gaps and missing captures remain evidence, not erased failures.']}

    # Select actual raw lines dynamically. Fill from available raw data, never
    # pad a short/failed capture with invented or duplicated success evidence.
    priority = []
    def choose(test):
        for line in raw:
            if test(line, fields(line)) and line not in priority:
                priority.append(line)
    choose(lambda line, item: item.get('stage') == 'dsi_video' and item.get('where') in ['host_enable', 'before_intf_enable'])
    choose(lambda line, item: 'probe=10 ' in line and item.get('stage') in ['video_buffer_begin', 'fine_summary'])
    edge_orders = {number(item, 'order') for item in fine if number(item, 'order') is not None and
                   (fault_order is None or abs(number(item, 'order') - fault_order) <= 2)}
    if len(edge_orders) > 6:
        edge_orders = set(sorted(edge_orders)[:2] + sorted(edge_orders)[-3:])
    choose(lambda line, item: 'probe=10 ' in line and item.get('stage') == 'fine_sample' and number(item, 'order') in edge_orders)
    choose(lambda line, item: 'probe=10 ' in line and item.get('stage') in ['clean_control', 'expanded_window'])
    important_orders = {value for value in [1, 2, fault_order, last['order'] if last else None,
                                           first_timeout['order'] if first_timeout else None] if value is not None}
    choose(lambda line, item: 'probe=10 ' in line and item.get('stage') in ['video_sample', 'video_control', 'video_lane'] and number(item, 'order') in important_orders)
    choose(lambda line, item: 'probe=10 ' in line and item.get('stage') == 'video_buffer_end')
    choose(lambda line, item: item.get('stage') == 'fb_sample')
    target = min(23, len(raw))
    for line in p9 + raw:
        if len(priority) >= target:
            break
        if line not in priority:
            priority.append(line)
    selected_set = set(priority[:25])
    terminal = next((line for line in p9 if fields(line).get('stage') == 'video_buffer_end'), None)
    if terminal and terminal not in selected_set:
        if len(selected_set) == 25:
            selected_set.remove(priority[24])
        selected_set.add(terminal)
    selected = [line for line in raw if line in selected_set]
    # Identical emitted lines can be duplicated by a transport; output once.
    selected = list(dict.fromkeys(selected))
    if len(selected) < 15:
        warnings.append(f'Only {len(selected)} decisive raw trace lines available; no fabricated padding')
    if sha(live_path) != live_sha:
        warnings.append('Kernel stream changed during analysis; outputs cover explicitly hashed read snapshot only')
    metrics['decisive_trace_line_count'] = len(selected)

    def save(name, content):
        with (run / name).open('x', encoding='utf-8', newline='\n') as output:
            output.write(content)

    contexts = set()
    for index, line in enumerate(live_lines):
        if re.search(r'TBX505X_TRACE:\s+probe=10(?:\s|$)', line):
            contexts.update(range(max(0, index - 2), min(len(live_lines), index + 3)))
    save('metrics-final.json', json.dumps(metrics, indent=2) + '\n')
    save('dmesg.txt', full)
    save('TBX505X_TRACE-all.txt', '\n'.join(raw) + '\n')
    save('TBX505X_TRACE-probe10-complete.txt', '\n'.join(p9) + '\n')
    save('DECISIVE_TRACE_LINES-final.txt', '\n'.join(selected) + '\n')
    save('PROBE10_TRACE_CONTEXT.txt', '\n'.join(live_lines[index] for index in sorted(contexts)) + '\n')
    save('FIFO_OBSERVATIONS.json', json.dumps(observations, indent=2) + '\n')
    save('PANEL_COMMAND_RESULTS.json', json.dumps(commands, indent=2) + '\n')
    print(json.dumps({key: metrics[key] for key in ['boot_id', 'module_rcs', 'probe09_trace_lines',
                       'last_clean', 'first_overflow', 'onset_clear_ops_guard', 'overflow_onset_bound_ns',
                       'fault_location_onset', 'fine_capture_cost', 'mini_control_cost', 'expanded_capture_cost',
                       'panel_commands', 'result_observations', 'warnings']}, indent=2))
    print('DECISIVE_LINES=' + str(len(selected)))


if __name__ == '__main__':
    main()
