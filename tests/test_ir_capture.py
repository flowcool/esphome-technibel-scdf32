"""Replay sniffer events through the HA package templates without sending ntfy."""

import hashlib
import json
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import yaml
from jinja2 import StrictUndefined
from jinja2.nativetypes import NativeEnvironment

ROOT = Path(__file__).resolve().parents[1]
LOCAL_TIME = ZoneInfo("Europe/Zurich")
ENV = NativeEnvironment(undefined=StrictUndefined)
ENV.globals.update(
    as_timestamp=datetime.timestamp, as_local=lambda time: time.astimezone(LOCAL_TIME)
)
ENV.filters["to_json"] = json.dumps
ENV.filters["sha256"] = lambda value: hashlib.sha256(value.encode()).hexdigest()


def render(template, variables):
    if not isinstance(template, str) or ("{{" not in template and "{%" not in template):
        return template
    return ENV.from_string(template).render(variables)


class CaptureReplay(unittest.TestCase):
    def test_recorded_frames_and_repeated_burst(self):
        package = yaml.safe_load((ROOT / "homeassistant/technibel_ir_capture.yaml").read_text())
        archive, publish = package["automation"]
        config = package["template"][0]
        self.assertEqual(config["triggers"], archive["triggers"])
        sensor = config["sensor"][0]
        self.assertEqual(publish["triggers"][0]["entity_id"], sensor["default_entity_id"])
        self.assertIsNone(publish["triggers"][0]["to"])

        campaign = ROOT / "docs/captures/fan-campaign-2026-08-15.jsonl"
        captures = {
            capture["operator_label"]: capture
            for capture in map(json.loads, campaign.read_text().splitlines())
            if "raw" in capture
        }
        events = [
            (0, captures["FAN 4"]),
            (1, captures["FAN 4 repeat"]),
            (2, captures["AUTO trailing packet"]),
            (3, captures["FAN 4"]),
            (3.5, captures["AUTO trailing packet"]),
            (4, captures["FAN 3"]),
            (8, captures["FAN 4 repeat"]),
            (14, captures["FAN 4"]),
        ]
        start = datetime(2026, 8, 15, 14, tzinfo=timezone.utc)
        state = SimpleNamespace(state="unknown", attributes={})
        notifications = []
        for seconds, capture in events:
            with self.subTest(seconds=seconds):
                time = start + timedelta(seconds=seconds)
                data = {
                    "captured_at": capture["captured_at"],
                    "symbol_count": str(capture["symbol_count"]),
                    "raw": ",".join(map(str, capture["raw"])),
                }
                variables = {
                    "trigger": SimpleNamespace(event=SimpleNamespace(data=data, time_fired=time)),
                    "this": state,
                }
                archived = render(archive["actions"][0]["data"]["message"], variables)
                self.assertEqual(archived, data)
                for name, template in config["variables"].items():
                    variables[name] = render(template, variables)
                if not all(
                    render(condition["value_template"], variables)
                    for condition in config["conditions"]
                ):
                    continue
                new_state = SimpleNamespace(
                    state=render(sensor["state"], variables),
                    attributes={
                        key: render(value, variables)
                        for key, value in sensor["attributes"].items()
                    },
                )
                if state.state != new_state.state:
                    action, notify = publish["actions"]
                    self.assertEqual(action["event"], "technibel_ir_capture_burst")
                    self.assertEqual(notify["action"], "notify.send_message")
                    output = {"trigger": SimpleNamespace(to_state=new_state)}
                    event = {
                        key: render(value, output) for key, value in action["event_data"].items()
                    }
                    message = render(notify["data"]["message"], output)
                    notifications.append((seconds, event, message))
                state = new_state

        self.assertEqual([seconds for seconds, _, _ in notifications], [0, 2, 4, 14])
        self.assertEqual(
            [event["capture_class"] for _, event, _ in notifications],
            ["long", "short", "long", "long"],
        )
        for _, event, message in notifications:
            self.assertEqual(event["symbol_count"], 35 if event["capture_class"] == "short" else 99)
            self.assertIn(event["received_at"], message)
            self.assertTrue(event["received_at"].endswith("CEST"))
            self.assertIn(f'{event["symbol_count"]} symbols ({event["capture_class"]})', message)
            for item in ("ambient", "setpoint", "mode", "fan", "clock", "timer", "schedule"):
                self.assertIn(item, message)


if __name__ == "__main__":
    unittest.main()
