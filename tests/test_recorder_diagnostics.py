"""Regression coverage for the Recorder projection of S8 OMNI diagnostics.

Extract the entity classes with lightweight HA base-class substitutes, so these
tests run in the repository's dependency-free unittest suite. This checks the
integration contract, not HA Recorder's runtime or SQL row count.
"""
from __future__ import annotations

import ast
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
import unittest


COMPONENT = Path(__file__).resolve().parents[1] / "custom_components/s8_omni"


class StubOmniEntity:
    def __init__(self, coordinator, key):
        self.coordinator = coordinator
        self.key = key


class StubHAEntity:
    _unrecorded_attributes = frozenset()


def load_entity(filename, class_name):
    path = COMPONENT / filename
    module = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    entity_class = next(
        node for node in module.body
        if isinstance(node, ast.ClassDef) and node.name == class_name
    )
    namespace = {
        "S8OmniEntity": StubOmniEntity,
        "BinarySensorEntity": StubHAEntity,
        "SensorEntity": StubHAEntity,
        "BinarySensorDeviceClass": SimpleNamespace(CONNECTIVITY="connectivity"),
        "SensorDeviceClass": SimpleNamespace(TIMESTAMP="timestamp"),
        "EntityCategory": SimpleNamespace(DIAGNOSTIC="diagnostic"),
    }
    exec(compile(ast.Module(body=[entity_class], type_ignores=[]), str(path), "exec"), namespace)
    return namespace[class_name]


Connection = load_entity("binary_sensor.py", "S8LocalConnectionBinary")
LastTelemetry = load_entity("sensor.py", "S8LastTelemetrySensor")


def recorded_attributes(entity):
    """Model the attribute filter; do not model Recorder's state-row handling."""
    return {
        key: value
        for key, value in entity.extra_state_attributes.items()
        if key not in entity._unrecorded_attributes
    }


class RecorderDiagnosticsTests(unittest.TestCase):
    def setUp(self):
        self.coordinator = SimpleNamespace(
            last_poll_success=None,
            last_successful_update=None,
            telemetry_status="no_data",
            scan_interval_seconds=5,
            stale_after_seconds=15,
        )
        self.connection = Connection(self.coordinator)
        self.timestamp = LastTelemetry(self.coordinator)
        self.start = datetime(2026, 1, 1, tzinfo=timezone.utc)

    def test_only_duplicate_timestamp_is_unrecorded(self):
        self.assertEqual(
            self.connection._unrecorded_attributes, frozenset({"last_successful_update"})
        )
        self.assertIn("last_successful_update", self.connection.extra_state_attributes)
        self.assertEqual(
            set(recorded_attributes(self.connection)),
            {
                "channel", "poll_state", "telemetry_status", "has_successful_snapshot",
                "scan_interval_seconds", "stale_after_seconds",
            },
        )

    def test_successful_polls_share_recorded_attributes_but_keep_live_timestamp(self):
        self.coordinator.last_poll_success = True
        self.coordinator.telemetry_status = "current"
        history = set()
        live_times = set()
        for index in range(360):
            instant = self.start + timedelta(seconds=index * 5)
            self.coordinator.last_successful_update = instant
            self.assertTrue(self.connection.is_on)
            self.assertTrue(self.timestamp.available)
            self.assertEqual(self.timestamp.native_value, instant)
            live = self.connection.extra_state_attributes
            self.assertEqual(live["last_successful_update"], instant.isoformat())
            live_times.add(live["last_successful_update"])
            history.add(tuple(sorted(recorded_attributes(self.connection).items())))
        self.assertEqual(len(live_times), 360)
        self.assertEqual(len(history), 1)

    def test_no_data_failure_and_recovery_remain_distinguishable(self):
        self.assertTrue(self.connection.available)
        self.assertIsNone(self.connection.is_on)
        self.assertFalse(self.timestamp.available)
        self.assertEqual(recorded_attributes(self.connection)["poll_state"], "unknown")
        self.coordinator.last_poll_success = False
        self.assertFalse(self.connection.is_on)
        self.assertTrue(self.connection.available)
        self.assertEqual(recorded_attributes(self.connection)["poll_state"], "failed")
        self.assertFalse(recorded_attributes(self.connection)["has_successful_snapshot"])

        self.coordinator.last_poll_success = True
        self.coordinator.last_successful_update = self.start
        self.coordinator.telemetry_status = "current"
        self.assertTrue(self.connection.is_on)
        self.assertTrue(recorded_attributes(self.connection)["has_successful_snapshot"])
        self.assertEqual(recorded_attributes(self.connection)["telemetry_status"], "current")

        self.coordinator.last_poll_success = False
        self.coordinator.telemetry_status = "stale"
        self.assertFalse(self.connection.is_on)
        self.assertTrue(self.connection.available)
        self.assertEqual(recorded_attributes(self.connection)["poll_state"], "failed")
        self.assertEqual(recorded_attributes(self.connection)["telemetry_status"], "stale")
        self.assertTrue(self.timestamp.available)
        self.assertEqual(self.timestamp.native_value, self.start)
        self.assertEqual(
            self.connection.extra_state_attributes["last_successful_update"], self.start.isoformat()
        )

        self.coordinator.last_poll_success = True
        self.coordinator.last_successful_update = self.start + timedelta(seconds=20)
        self.coordinator.telemetry_status = "current"
        self.assertTrue(self.connection.is_on)
        self.assertEqual(recorded_attributes(self.connection)["poll_state"], "success")
        self.assertEqual(recorded_attributes(self.connection)["telemetry_status"], "current")
        self.assertEqual(self.timestamp.native_value, self.coordinator.last_successful_update)


if __name__ == "__main__":
    unittest.main()
