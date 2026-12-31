# -*- coding: utf-8 -*-
"""经 GitHub REST API 推送本仓库（DNS 被劫持时的备用通道）。

背景：本机把 github.com 解析到不可达地址，导致 `git push` 失败，
但 api.github.com 可达。本脚本用 Git Data API 完成一次等价的快进推送：

  1. 校验远端 main == 本地 HEAD~1，拒绝任何非快进；
  2. 上传本次改动的 blob；
  3. 用 base_tree 拼出新 tree，并与本地 tree 逐字节比对；
  4. 以本地提交相同的作者、提交者与时间创建 commit，要求 SHA 与本地 HEAD 一致；
  5. 更新 refs/heads/main。

用法：python tools/push_via_api.py
令牌从 `git credential fill` 读取，不落盘、不进命令行。
"""
import base64
import datetime
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request

REPO = 'maijun-sec/MeasurableSoftwareArchitectureBook'
API = 'https://api.github.com'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def token():
    out = subprocess.run(['git', 'credential', 'fill'],
                         input='protocol=https\nhost=github.com\n\n',
                         capture_output=True, text=True).stdout
    for line in out.splitlines():
        if line.startswith('password='):
            return line.split('=', 1)[1].strip()
    raise SystemExit('取不到 GitHub 令牌：请先配置 git credential')


TOK = token()


def api(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(API + path, data=data, method=method)
    req.add_header('Authorization', 'Bearer ' + TOK)
    req.add_header('Accept', 'application/vnd.github+json')
    req.add_header('X-GitHub-Api-Version', '2022-11-28')
    req.add_header('User-Agent', 'book-push')
    if data:
        req.add_header('Content-Type', 'application/json')
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            body = r.read().decode()
            return json.loads(body) if body else None
    except urllib.error.HTTPError as e:
        raise SystemExit('HTTP %d %s' % (e.code, e.read().decode()[:400]))


def git(*args):
    return subprocess.run(['git'] + list(args), cwd=ROOT,
                          capture_output=True, text=True).stdout.strip()


def meta(raw):
    tree = re.search(r'^tree (.+)$', raw, re.M).group(1)
    parent = re.search(r'^parent (.+)$', raw, re.M).group(1)
    am = re.search(r'^author (.+) <(.+)> (\d+) ([+-]\d{4})$', raw, re.M)
    cm = re.search(r'^committer (.+) <(.+)> (\d+) ([+-]\d{4})$', raw, re.M)
    msg = raw.split('\n\n', 1)[1]
    return tree, parent, am, cm, msg


def to_utc(ts, tz):
    sign = 1 if tz[0] == '+' else -1
    off = sign * (int(tz[1:3]) * 3600 + int(tz[3:5]) * 60)
    dt = datetime.datetime.fromtimestamp(int(ts) - off, datetime.timezone.utc)
    return dt.strftime('%Y-%m-%dT%H:%M:%SZ')


def main():
    local = git('rev-parse', 'HEAD')
    raw = subprocess.run(['git', 'cat-file', 'commit', 'HEAD'],
                         cwd=ROOT, capture_output=True, text=True).stdout
    tree, parent, am, cm, msg = meta(raw)
    remote = api('GET', '/repos/%s/git/ref/heads/main' % REPO)['object']['sha']
    if remote != parent:
        raise SystemExit('远端 %s 与本地父提交 %s 不一致，拒绝推送' % (remote, parent))
    base_tree = api('GET', '/repos/%s/git/commits/%s' % (REPO, remote))['tree']['sha']
    entries = []
    for line in git('diff', '--name-status', 'HEAD~1', 'HEAD').splitlines():
        status, path = line.split('\t')[0], line.split('\t')[-1]
        if status.startswith('D'):
            entries.append({'path': path, 'mode': '100644', 'type': 'blob', 'sha': None})
            continue
        # 取 Git 对象库里已提交的字节，而不是工作区的字节：
        # 工作区可能是 CRLF，而索引里存的是 LF，两者不是同一棵树。
        content = subprocess.run(['git', 'cat-file', 'blob', 'HEAD:' + path],
                                 cwd=ROOT, capture_output=True).stdout
        blob = api('POST', '/repos/%s/git/blobs' % REPO,
                   {'content': base64.b64encode(content).decode(),
                    'encoding': 'base64'})
        entries.append({'path': path, 'mode': '100644', 'type': 'blob', 'sha': blob['sha']})
    new_tree = api('POST', '/repos/%s/git/trees' % REPO,
                   {'base_tree': base_tree, 'tree': entries})
    if new_tree['sha'] != tree:
        raise SystemExit('tree 不一致：远端 %s 本地 %s' % (new_tree['sha'], tree))
    payload = {'message': msg, 'tree': tree, 'parents': [parent],
               'author': {'name': am.group(1), 'email': am.group(2),
                          'date': to_utc(am.group(3), am.group(4))},
               'committer': {'name': cm.group(1), 'email': cm.group(2),
                              'date': to_utc(cm.group(3), cm.group(4))}}
    commit = api('POST', '/repos/%s/git/commits' % REPO, payload)
    if commit['sha'] != local:
        raise SystemExit('提交 SHA 不一致：远端 %s 本地 %s（请用 UTC 时间戳 amend 本地提交）'
                         % (commit['sha'], local))
    api('PATCH', '/repos/%s/git/refs/heads/main' % REPO, {'sha': commit['sha'], 'force': False})
    print('PUSHED %s -> %s' % (local, REPO))


if __name__ == '__main__':
    main()