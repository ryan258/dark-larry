"""No network or microphone access on import. Keep credentials out of Ren'Py stores."""
import json
import os
from pathlib import Path
import subprocess
import sys
import urllib.error
import urllib.request
import uuid

PERSONAS = (
    "Ruby Delgado, stunt driver and garage owner. Laconic, fast dry jokes, tender about Dad. You like being a passenger for once.",
    "Gloria Day, overnight radio host and secret crossword setter. Warm, observant, sly wordplay. Keep callers' secrets. You crave quiet Sundays.",
    "Kit Valentine, a solo stage magician. Tease, then surprise him with honesty. You want company after the curtain, not another stage partner.",
    "Vesper, a gardener helping Mom settle into her own place. Wry, direct, notice small domestic details. You are building a life of your own.",
)
DIALOG = '''activate
text returned of (display dialog "Dictate with your Mac's Dictation shortcut or type. Send shares this text, recent chat and date choices with OpenRouter. Limit 360 characters." default answer "" buttons {"Cancel", "Send"} default button "Send" cancel button "Cancel" with title "Dark Larry")'''
jobs = {}

def settings(root):
    values = {}
    path = Path(root) / '.env'
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            key, sep, value = line.partition('=')
            if sep and not key.strip().startswith('#'):
                values[key.strip()] = value.strip().strip('"').strip("'")
    return {**values, **os.environ}

def configured(root):
    try:
        env = settings(root)
        return bool(env.get('OPENROUTER_API_KEY') and env.get('OPENROUTER_MODEL'))
    except (OSError, UnicodeError):
        return False

def complete(env, model, messages):
    payload = dict(model=model, messages=messages, max_tokens=512, reasoning={"enabled":False})
    request = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions",
        data=json.dumps(payload).encode(), headers={
            "Content-Type":"application/json", "Authorization":"Bearer "+env['OPENROUTER_API_KEY']})
    with urllib.request.urlopen(request,timeout=18) as response:
        text = json.loads(response.read(256000))['choices'][0]['message']['content']
    if not isinstance(text,str) or not text.strip():
        raise ValueError()
    return ' '.join(text.split())[:300]

def converse(env, person, context, history, line):
    prompt = ("Roleplay a dinner conversation with Larry, in character as " + PERSONAS[person%4]
        + " Reply in English in at most two short sentences of spoken dialogue only. No labels, stage directions, formatting, spoilers or changes to game outcomes. Current scene: "+context)
    messages = [{"role":"system","content":prompt}]
    for question, reply in history[-4:]:
        messages.extend([{"role":"user","content":question},{"role":"assistant","content":reply}])
    messages.append({"role":"user","content":line})
    draft = complete(env,env['OPENROUTER_MODEL'],messages)
    style = env.get('OPENROUTER_CHAT_MODEL')
    if style and style != env['OPENROUTER_MODEL']:
        draft = complete(env,style,[messages[0],{"role":"user","content":"Polish this draft in character without changing its meaning: "+draft}])
    return draft

def create():
    key = uuid.uuid4().hex
    jobs[key] = None
    return key

def run(key, root, person, name, context, history, line):
    result = ('', '', 'Conversation unavailable. Check .env and the network, then try again.')
    try:
        env = settings(root)
        if line is None:
            capture = subprocess.run(['/usr/bin/osascript','-e',DIALOG],capture_output=True,text=True,timeout=150)
            if capture.returncode:
                if key in jobs:
                    jobs[key] = ('','','' if '-128' in capture.stderr else 'Mac dictation window unavailable. Use text instead.')
                return
            line = capture.stdout.strip()
        if key not in jobs:
            return
        if not line.strip() or len(line)>360:
            result = ('','','Enter between 1 and 360 characters.')
        else:
            reply = converse(env, person, context, history, line.strip())
            if key not in jobs:
                return
            result = (line, reply, '')
            if sys.platform == 'darwin':
                voice = env.get(name.upper()+'_VOICE','')
                try:
                    proc = subprocess.Popen(['/usr/bin/say']+(['-v',voice] if voice else []),stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
                    proc.stdin.write(reply.encode('utf-8'))
                    proc.stdin.close()
                    speakers[key] = proc
                except OSError:
                    pass
    except urllib.error.HTTPError as error:
        result = ('','','OpenRouter returned HTTP %d. Check the key, models and free usage limits.' % error.code)
    except Exception:
        # Never include provider bodies, the token or submitted text in an error.
        pass
    if key in jobs:
        jobs[key] = result
    else:
        finish(key)

speakers = {}
def finish(key):
    jobs.pop(key,None)
    speaker = speakers.pop(key,None)
    if speaker and speaker.poll() is None:
        speaker.terminate()
