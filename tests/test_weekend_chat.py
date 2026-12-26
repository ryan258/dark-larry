"""Offline tests only. Never consult the player's own .env or send traffic."""
from pathlib import Path
import json
import sys
import unittest
from unittest.mock import patch, MagicMock
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "game/python-packages"))
import weekend_chat as chat

class Conversation(unittest.TestCase):
    env = dict(OPENROUTER_API_KEY="unused",OPENROUTER_MODEL="brain",OPENROUTER_CHAT_MODEL="style")

    @patch.object(chat.urllib.request,"urlopen")
    def test_persona_memory_and_style(self, send):
        send.return_value.__enter__.return_value.read.return_value = json.dumps({"choices":[{"message":{"content":"Tell me more."}}]}).encode()
        for person in range(4,8):
            send.reset_mock()
            answer = chat.converse(self.env,person,"Sunday",[(str(i),"reply") for i in range(7)],"Hello")
            self.assertEqual(answer,"Tell me more.")
            primary, style = [json.loads(call.args[0].data) for call in send.call_args_list]
            self.assertEqual([primary["model"],style["model"]],["brain","style"])
            self.assertIn(chat.PERSONAS[person-4],primary["messages"][0]["content"])
            self.assertIn("Sunday",primary["messages"][0]["content"])
            self.assertEqual(primary["messages"][1]["content"],"3")
            self.assertNotIn("unused",str(primary))

    @patch.object(chat,"settings",return_value=env)
    @patch.object(chat,"converse",return_value="Nice drive.")
    @patch.object(chat.subprocess,"Popen")
    @patch.object(chat.subprocess,"run")
    @patch.object(chat.sys,"platform","darwin")
    def test_review_and_speech(self, dialog, say, ask, settings):
        dialog.return_value = MagicMock(returncode=0,stdout="The coast?\n")
        key = chat.create()
        chat.run(key,".",4,"Ruby","Road",[],None)
        self.assertEqual(chat.jobs[key],("The coast?","Nice drive.",""))
        say.return_value.stdin.write.assert_called_once_with(b"Nice drive.")
        chat.finish(key)
        self.assertNotIn(key,chat.jobs)
        self.assertNotIn(key,chat.speakers)
        dialog.return_value = MagicMock(returncode=1,stderr="cancel -128")
        key = chat.create()
        chat.run(key,".",4,"Ruby","Road",[],None)
        self.assertEqual(ask.call_count,1)
        chat.finish(key)

    @patch.object(chat,"settings",return_value=env)
    @patch.object(chat,"converse",side_effect=ValueError("private"))
    def test_failure(self,ask,settings):
        key = chat.create()
        chat.run(key,".",7,"Vesper","Garden",[],"Hello")
        self.assertNotIn("private",chat.jobs[key][2])
        self.assertTrue(chat.jobs[key][2])
        chat.finish(key)

if __name__ == "__main__":
    unittest.main()
